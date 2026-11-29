"""Offline behavior contracts; no model downloads or native qualification.

Set HERMES_PIPELINE_LABS to a path-separated list of candidate lab checkouts to
run their existing entrypoints against the same output and error cases.
"""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from hermes_pipeline import download_hermes_dataset as download

ROOT = Path(__file__).resolve().parents[1]
LABS = [Path(p).resolve() for p in os.environ.get("HERMES_PIPELINE_LABS", "").split(os.pathsep) if p]


class SharedPipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        self.env = os.environ.copy()
        self.env["PYTHONPATH"] = str(ROOT) + os.pathsep + self.env.get("PYTHONPATH", "")

    def entrypoints(self, helper):
        return [["-m", f"hermes_pipeline.{helper}"]] + [
            [str(lab / "scripts" / f"{helper}.py")] for lab in LABS
        ]

    def run_cli(self, entry, *args):
        return subprocess.run([sys.executable, *entry, *map(str, args)], cwd=self.work,
                              env=self.env, text=True, capture_output=True, timeout=20)

    def test_dataset_outputs_dedup_alias_and_exit_errors(self):
        raw = self.work / "raw data"
        raw.mkdir()
        rows = [{"id": f"case-{i}", "messages": [{"role": "user", "content": f"q{i}"},
                 {"role": "assistant", "content": f"a{i}"}]} for i in range(10)]
        (raw / "synthetic.jsonl").write_text("\n".join(map(json.dumps, rows + [rows[0], {"bad": True}])) + "\nnot json\n")
        expected = None
        for i, entry in enumerate(self.entrypoints("build_dataset")):
            with self.subTest(entry=entry):
                output = self.work / f"splits {i}"
                result = self.run_cli(entry, "--input-dir", raw, "--output-dir", output, "--dedup")
                self.assertEqual(result.returncode, 0, result.stderr)
                actual = {p.name: p.read_bytes() for p in output.glob("*.jsonl")}
                self.assertEqual(set(actual), {"train.jsonl", "val.jsonl", "valid.jsonl", "test.jsonl"})
                self.assertEqual(actual["valid.jsonl"], actual["val.jsonl"])
                self.assertEqual([len(actual[p].splitlines()) for p in ("train.jsonl", "val.jsonl", "test.jsonl")], [8, 1, 1])
                self.assertIn("Total conversations: 10", result.stdout)
                self.assertIn("Warning: Skipping invalid JSON", result.stdout)
                if expected is None:
                    expected = actual
                self.assertEqual(actual, expected)
                result = self.run_cli(entry, "--train-split", ".1")
                self.assertEqual(result.returncode, 1)
                self.assertIn("splits must sum to 1.0", result.stderr)
                result = self.run_cli(entry, "--input-dir", self.work / "absent")
                self.assertEqual(result.returncode, 1)
                self.assertIn("No JSONL files found", result.stderr)

    def test_bakeoff_remains_an_explicit_stub(self):
        prompts = self.work / "prompts.jsonl"
        prompts.write_text(json.dumps({"prompt": "synthetic question"}) + "\n")
        for i, entry in enumerate(self.entrypoints("bakeoff")):
            with self.subTest(entry=entry):
                output = self.work / f"bakeoff-{i}.jsonl"
                result = self.run_cli(entry, "--prompts", prompts, "--models", "one", "two", "--output", output)
                self.assertEqual(result.returncode, 0, result.stderr)
                rows = [json.loads(line) for line in output.read_text().splitlines()]
                self.assertEqual([r["model"] for r in rows], ["one", "two"])
                self.assertEqual(rows[0]["response"], "[Stub response for one] synthetic question...")
                self.assertIn("Saved 2 results", result.stdout)
                result = self.run_cli(entry)
                self.assertEqual(result.returncode, 2)
                self.assertIn("--prompts", result.stderr)

    def test_training_dry_run_needs_no_native_import_and_uses_cwd(self):
        # Importing a native module would fail explicitly even on MLX-capable hosts.
        blocked = self.work / "blocked"
        blocked.mkdir()
        for name in ("mlx", "mlx_lm"):
            (blocked / f"{name}.py").write_text('raise RuntimeError("native import forbidden in offline dry run")\n')
        self.env["PYTHONPATH"] = str(blocked) + os.pathsep + self.env["PYTHONPATH"]
        config = self.work / "config with spaces.yaml"
        config.write_text("model: synthetic-model\ndata: relative data\nadapter_path: relative adapters\nseed: 7\n")
        for entry in self.entrypoints("train"):
            with self.subTest(entry=entry):
                result = self.run_cli(entry, "--config", config, "--dry-run")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Data path: {self.work / 'relative data'}", result.stdout)
                self.assertIn(f"Adapter path: {self.work / 'relative adapters'}", result.stdout)
                self.assertFalse((self.work / "relative adapters").exists())
                self.assertIn("Dry run complete.", result.stdout)
                result = self.run_cli(entry)
                self.assertEqual(result.returncode, 2)
                self.assertIn("--config", result.stderr)

    def test_compare_dry_run_and_required_arguments(self):
        for entry in self.entrypoints("compare"):
            with self.subTest(entry=entry):
                result = self.run_cli(entry, "--base-model", "base", "--ft-model", "candidate",
                                      "--prompts", "absent.jsonl", "--output", "report.html", "--dry-run")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("FT adapter:  (none)", result.stdout)
                self.assertIn("Output:      report.html", result.stdout)
                self.assertFalse((self.work / "report.html").exists())
                self.assertEqual(self.run_cli(entry).returncode, 2)

    def test_download_conversion_and_explicit_lab_root_without_network(self):
        lab = self.work / "lab with ' quotes"
        lab.mkdir()
        example = {"conversations": [{"from": "human", "value": "q"}, {"from": "gpt", "value": "a"}]}
        self.assertEqual(download.convert_conversations(example), {"messages": [
            {"role": "user", "content": "q"}, {"role": "assistant", "content": "a"}]})
        with patch.object(sys, "argv", ["download", "--profile", "smoke", "--hermes3-lines", "0"]), \
             patch.object(download, "download_hermes3_dataset", return_value=2) as hermes, \
             patch.object(download, "download_raw_json", return_value=1) as raw, \
             patch.object(download.os, "system", return_value=256) as command, \
             contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertIsNone(download.main(repo_dir=lab))
        self.assertEqual(hermes.call_args.args[0], lab / "data/raw/hermes3_dataset.jsonl")
        self.assertIsNone(hermes.call_args.kwargs["max_lines"])
        self.assertEqual(raw.call_count, 4)
        self.assertTrue(all(c.args[1].parent == lab / "data/raw/_hermes_fc" for c in raw.call_args_list))
        tokens = shlex.split(command.call_args.args[0])
        self.assertEqual(tokens[:4], ["cd", str(lab), "&&", sys.executable])
        self.assertIn(str(lab / "data/splits"), tokens)
        # Preserve the original diagnostic and return behavior; do not claim this is a new failure policy.
        self.assertIn("Dataset pipeline failed with exit code 256", out.getvalue())

    def test_download_builder_uses_parent_interpreter_with_different_path(self):
        lab = self.work / "standalone lab"
        (lab / "scripts").mkdir(parents=True)
        (lab / "scripts/build_dataset.py").write_text(
            "from hermes_pipeline.build_dataset import main\nraise SystemExit(main())\n")
        fake_bin = self.work / "bin"
        fake_bin.mkdir()
        marker = self.work / "wrong-interpreter"
        fake_python = fake_bin / "python3"
        fake_python.write_text(f"#!{sys.executable}\nfrom pathlib import Path\nPath({str(marker)!r}).touch()\nraise SystemExit(99)\n")
        fake_python.chmod(0o755)

        def synthetic_download(path, max_lines):
            path.write_text(json.dumps({"messages": [
                {"role": "user", "content": "q"}, {"role": "assistant", "content": "a"}]}) + "\n")
            return 1

        with patch.dict(os.environ, self.env | {"PATH": str(fake_bin)}), \
             patch.object(sys, "argv", ["download", "--profile", "smoke"]), \
             patch.object(download, "download_hermes3_dataset", side_effect=synthetic_download), \
             patch.object(download, "download_raw_json", return_value=0), \
             contextlib.redirect_stdout(io.StringIO()) as out:
            download.main(repo_dir=lab)
        self.assertFalse(marker.exists(), "builder used unrelated PATH python3")
        self.assertTrue((lab / "data/splits/test.jsonl").exists())
        self.assertEqual(len((lab / "data/splits/test.jsonl").read_text().splitlines()), 1)
        self.assertIn("=== Split sizes ===", out.getvalue())

    def test_download_entrypoint_retains_script_location_contract(self):
        for lab in LABS:
            with self.subTest(lab=lab):
                spec = importlib.util.spec_from_file_location("download_compat", lab / "scripts/download_hermes_dataset.py")
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                with patch.object(module, "_main", return_value=None) as main:
                    module.main()
                main.assert_called_once_with(repo_dir=lab)
                self.assertEqual(module.RAW_DIR, lab / "data/raw")

    def test_launcher_preserves_cwd_arguments_environment_and_exit(self):
        lab = self.work / "model lab"
        lab.mkdir()
        fake = self.work / "python recorder"
        fake.write_text(f"#!{sys.executable}\nimport json, os, sys\nfrom pathlib import Path\nPath(os.environ['RECORD']).write_text(json.dumps({{'argv': sys.argv[1:], 'cwd': os.getcwd(), 'hf': os.environ['HF_HOME'], 'pythonpath': os.environ['PYTHONPATH']}}))\nraise SystemExit(17)\n")
        fake.chmod(0o755)
        env = self.env | {"PYTHON": str(fake), "RECORD": str(self.work / "record.json"),
                         "HERMES_STORAGE_ROOT": str(self.work / "storage"), "HERMES_HUB_ROOT": str(ROOT)}
        launchers = [(ROOT / "hermes_pipeline/run_train.sh", [str(lab)], lab)] + [
            (p / "scripts/run_train.sh", [], p) for p in LABS]
        for launcher, prefix, cwd in launchers:
            for args in ([], ["config with spaces.yaml", "--dry-run"]):
                with self.subTest(launcher=launcher, args=args):
                    result = subprocess.run(["bash", str(launcher), *prefix, *args], cwd=self.work,
                                            env=env, text=True, capture_output=True, timeout=20)
                    self.assertEqual(result.returncode, 17, result.stderr)
                    record = json.loads((self.work / "record.json").read_text())
                    config = args[0] if args else "scripts/train_config.yaml"
                    self.assertEqual(record["argv"], ["scripts/train.py", "--config", config, *args[1:]])
                    self.assertEqual(record["cwd"], str(cwd))
                    self.assertEqual(record["pythonpath"].split(os.pathsep)[0], str(ROOT))
                    self.assertTrue(record["hf"].startswith(str(self.work / "storage")))


if __name__ == "__main__":
    unittest.main()
