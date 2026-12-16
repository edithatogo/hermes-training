import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from models_lang_decisions.contract import ContractError
from models_lang_decisions.runner import run_bundle
from scripts.native_decision_trial import PROTOCOL, build_bundle, main, score_run

MODEL = "baselabs/elephant-1"
GOLD = ("lookup_customer", "create_ticket__assign_ticket", "escalate")


def answer(request, choice):
    criteria = request["questions"]["tool_plan"]["criteria"]
    return {
        "model": request["model"],
        "answers": {"tool_plan": {
            "choice": choice, "probabilities": {name: float(name == choice) for name in criteria},
            "confidence": 0.4,
        }},
        "usage": {"input_tokens": 100, "output_tokens": 1},
    }


def perfect_replay(bundle):
    labels = iter(GOLD)
    return run_bundle(bundle, lambda request: answer(request, next(labels)), execution_mode="replay")


class NativeDecisionTrialTests(unittest.TestCase):
    def test_all_three_models_export_the_existing_three_cases(self):
        protocol = json.loads(PROTOCOL.read_text())
        for model, revision in protocol["candidate_revisions"].items():
            with self.subTest(model=model):
                bundle = build_bundle(model)
                self.assertEqual(bundle["checkpoint_revision"], revision)
                self.assertEqual(len(bundle["requests"]), 3)
                second = bundle["requests"][1]["request"]
                self.assertIn("create_ticket__assign_ticket", second["questions"]["tool_plan"]["criteria"])
                self.assertNotIn("expected", second["state"])
                self.assertNotIn("tool_calls", second["state"])
                self.assertTrue(all("escalate" in row["request"]["questions"]["tool_plan"]["criteria"] for row in bundle["requests"]))

    def test_saved_oracle_replay_scores_plans_without_inference_or_generation_claim(self):
        bundle = build_bundle(MODEL)
        report = score_run(bundle, perfect_replay(bundle))
        self.assertEqual(report["all_case_plan_accuracy"], 1)
        self.assertEqual(report["choice_brier"], 0)
        self.assertEqual(report["choice_log_loss"], 0)
        self.assertEqual(report["coverage"], 2 / 3)
        self.assertEqual(report["deterministic_baseline"]["plan_accuracy"], 1 / 3)
        self.assertFalse(report["inference_executed"])
        self.assertEqual(report["source_execution_mode"], "replay")
        self.assertFalse(report["source_inference_executed"])
        self.assertEqual(report["new_requests"], 0)
        self.assertFalse(report["generation_or_argument_accuracy_measured"])
        self.assertEqual(report["rows"][0]["provider_confidence"], 0.4)
        self.assertEqual(report["rows"][0]["usage"]["output_tokens"], 1)

    def test_missing_and_unsafe_plans_stay_in_the_denominator(self):
        bundle = build_bundle(MODEL)
        labels = iter((None, "escalate", "lookup_customer"))
        def invoke(request):
            choice = next(labels)
            if choice is None:
                raise OSError("unavailable")
            return answer(request, choice)
        run = run_bundle(bundle, invoke, execution_mode="replay")
        del run["records"][0]["normalized"]
        report = score_run(bundle, run)
        self.assertEqual(report["cases"], 3)
        self.assertEqual(report["valid_responses"], 2)
        self.assertEqual(report["failed_responses"], 1)
        self.assertEqual(report["unsupported_tool_plan_errors"], 1)
        self.assertEqual(report["all_case_plan_accuracy"], 0)
        self.assertEqual(report["selective_error"], 1)

    def test_changed_task_or_preflight_cannot_be_scored(self):
        bundle = build_bundle(MODEL)
        changed = copy.deepcopy(bundle)
        changed["requests"][0]["request"]["state"]["messages"][1]["content"] = "changed"
        with self.assertRaisesRegex(ContractError, "frozen_bundle_mismatch"):
            score_run(changed, perfect_replay(bundle))
        with self.assertRaisesRegex(ContractError, "preflight_is_not_measurement"):
            score_run(bundle, run_bundle(bundle))
        with self.assertRaises(ContractError):
            build_bundle("not-enrolled")

    def test_cli_verifies_actual_bundle_file_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            frozen, run_path, output = (root / name for name in ("bundle.json", "run.json", "score.json"))
            self.assertEqual(main(["export", "--model", MODEL, "--output", str(frozen)]), 0)
            bundle = json.loads(frozen.read_text())
            run = perfect_replay(bundle)
            run["provenance"]["bundle_sha256"] = hashlib.sha256(frozen.read_bytes()).hexdigest()
            run_path.write_text(json.dumps(run))
            args = ["score", "--bundle", str(frozen), "--run", str(run_path), "--output", str(output)]
            self.assertEqual(main(args), 0)
            result = json.loads(output.read_text())
            self.assertEqual(result["all_case_plan_accuracy"], 1)
            self.assertEqual(result["bundle_sha256"], hashlib.sha256(frozen.read_bytes()).hexdigest())
            self.assertEqual(result["run_sha256"], hashlib.sha256(run_path.read_bytes()).hexdigest())
            frozen.write_text(json.dumps(bundle))
            with self.assertRaises(SystemExit):
                main(args[:-1] + [str(root / "tampered.json")])
            self.assertFalse((root / "tampered.json").exists())


if __name__ == "__main__":
    unittest.main()
