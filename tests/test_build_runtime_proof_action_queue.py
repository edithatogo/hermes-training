from __future__ import annotations

import unittest

from scripts.build_runtime_proof_action_queue import ROOT, build_queue, display_path, lane_for, next_command


def candidate(**overrides: object) -> dict[str, object]:
    data: dict[str, object] = {
        "id": "example/model",
        "family": "example",
        "role": "local-runtime",
        "environment": "mac-mlx",
        "parameters": "4B",
        "feasibility": "ready",
        "first_runtime": "MLX smoke",
        "notes": "",
    }
    data.update(overrides)
    return data


class RuntimeProofActionQueueTests(unittest.TestCase):
    def test_queue_source_paths_are_portable(self) -> None:
        self.assertEqual(display_path(ROOT / "MODEL_CANDIDATES.yaml"), "MODEL_CANDIDATES.yaml")

    def test_native_protocol_overrides_a_stale_generative_lane(self) -> None:
        item = candidate(inference_protocol="systemone", revision="a" * 40)
        command = next_command(item, "mac-runtime-proof")
        self.assertIn("/v1/systemone", command)
        self.assertNotIn("run_local_pilot_benchmark", command)

    def test_native_decision_contract_precedes_vision_or_embedding_keywords(self) -> None:
        item = candidate(
            id="baselabs/elephant-1", role="research-runtime",
            environment="specialist-runtime", inference_protocol="systemone",
            notes="Native decisions support vision; this is not an embedding model.",
        )
        self.assertEqual(lane_for(item, "needs-benchmark-or-proof", ""), "decision-runtime-proof")

    def test_native_decision_queue_preserves_pin_and_avoids_generative_pilots(self) -> None:
        item = candidate(
            id="baselabs/elephant-1", role="research-runtime",
            environment="specialist-runtime", inference_protocol="systemone",
            revision="2e80345f1e41b2c1eaff8ae2538c0ac657210c44",
            trial_plan="conductor/tracks/decision-model-trials_20261216/plan.md",
        )
        row = build_queue([item], [])[0]
        self.assertEqual(row["revision"], item["revision"])
        self.assertEqual(row["inference_protocol"], "systemone")
        self.assertFalse(row["execution_enabled"])
        self.assertIn("/v1/systemone", row["next_command"])
        self.assertIn(item["revision"], row["next_command"])
        self.assertIn("gh workflow run decision-model-candidates.yml", row["next_command"])
        self.assertIn("--repo edithatogo/hermes-training --ref main", row["next_command"])
        self.assertIn("representative Elephant preflight only", row["next_command"])
        self.assertIn("free public GPU capacity and quota", row["next_command"])
        self.assertIn("free-public-decision-runners.md", row["next_command"])
        self.assertNotIn("--mode live", row["next_command"])
        self.assertNotIn("$HERMES_EVAL_ROOT", row["next_command"])
        self.assertNotIn("run_local_pilot_benchmark", row["next_command"])
        self.assertNotIn("run_transformers_pilot_benchmark", row["next_command"])
        self.assertNotIn("run_sentence_transformers_embedding_benchmark", row["next_command"])

    def test_native_trial_ignores_paid_and_local_runtime_hints(self) -> None:
        for environment, runtime in (
            ("mac-mlx", "local MLX inference"),
            ("azure-cuda", "paid A100 Job"),
            ("hosted-api", "https://inference.baseten.co/v1/systemone"),
        ):
            with self.subTest(environment=environment):
                item = candidate(
                    inference_protocol="systemone", environment=environment,
                    first_runtime=runtime, revision="a" * 40,
                )
                command = next_command(item, "cloud-teacher-proof")
                self.assertIn("gh workflow run decision-model-candidates.yml", command)
                self.assertIn("execution stays deferred", command)
                self.assertIn("no paid or local fallback", command)
                self.assertNotIn(runtime, command)
                self.assertNotIn("source scripts/env.sh", command)
                self.assertNotIn("models_lang_decisions.runner", command)

    def test_speculative_decision_candidate_remains_watchlist(self) -> None:
        item = candidate(inference_protocol="systemone", role="watchlist", feasibility="speculative")
        self.assertEqual(lane_for(item, "needs-benchmark-or-proof", ""), "watchlist")

    def test_runtime_support_blocker_gets_distinct_lane(self) -> None:
        item = candidate()

        lane = lane_for(item, "blocked", "blocked by current local runtime support")

        self.assertEqual(lane, "runtime-support-upgrade")

    def test_runtime_support_upgrade_command_avoids_repeat_candidate_run(self) -> None:
        item = candidate(id="google/gemma-4-E2B")

        command = next_command(item, "runtime-support-upgrade")

        self.assertIn("Do not rerun the same candidate", command)
        self.assertNotIn("run_local_pilot_benchmark.py", command)

    def test_hf_transformers_runtime_proof_uses_bounded_transformers_pilot(self) -> None:
        item = candidate(id="google/gemma-4-E4B-it-qat-mobile-transformers", environment="hf-transformers")

        command = next_command(item, "mac-runtime-proof")

        self.assertIn("scripts/run_transformers_pilot_benchmark.py", command)
        self.assertIn("--device auto", command)
        self.assertIn("--require-no-extra-tool-text", command)
        self.assertIn("SSD-backed Hugging Face cache", command)

    def test_hf_transformers_command_is_not_overridden_by_gguf_runtime_text(self) -> None:
        item = candidate(
            id="DJLougen/Harmonic-9B",
            environment="hf-transformers",
            first_runtime="Transformers or GGUF smoke",
        )

        command = next_command(item, "mac-runtime-proof")

        self.assertIn("scripts/run_transformers_pilot_benchmark.py", command)
        self.assertNotIn("scripts/run_endpoint_pilot_benchmark.py", command)

    def test_lmstudio_non_gguf_command_uses_runtime_neutral_artifact_hint(self) -> None:
        item = candidate(
            id="openbmb/MiniCPM-V-4.6-GPTQ",
            environment="mac-lmstudio",
            first_runtime="LM Studio local smoke",
        )

        command = next_command(item, "mac-runtime-proof")

        self.assertIn("scripts/run_endpoint_pilot_benchmark.py", command)
        self.assertIn("smallest compatible local artifact", command)
        self.assertNotIn("smallest compatible GGUF", command)
        self.assertIn("--require-no-extra-tool-text", command)

    def test_lmstudio_gguf_command_uses_strict_endpoint_scoring(self) -> None:
        item = candidate(
            id="DJLougen/Harmonic-Hermes-9B-GGUF",
            environment="mac-lmstudio",
            first_runtime="llama.cpp / LM Studio / Ollama GGUF smoke",
        )

        command = next_command(item, "mac-runtime-proof")

        self.assertIn("scripts/run_endpoint_pilot_benchmark.py", command)
        self.assertIn("smallest compatible GGUF", command)
        self.assertIn("--require-no-extra-tool-text", command)

    def test_mlx_runtime_proof_uses_strict_local_scoring(self) -> None:
        item = candidate(id="deepsweet/Qwen3.6-35B-A3B-MLX-oQ4", environment="mac-mlx")

        command = next_command(item, "mac-runtime-proof")

        self.assertIn("scripts/run_local_pilot_benchmark.py", command)
        self.assertIn("--require-no-extra-tool-text", command)

    def test_prompt_profile_repair_uses_strict_local_scoring(self) -> None:
        item = candidate(id="mlx-community/gemma-4-E4B-it-qat-4bit", environment="mac-mlx")

        command = next_command(item, "prompt-profile-repair")

        self.assertIn("scripts/run_local_pilot_benchmark.py", command)
        self.assertIn("strict-profile-repair", command)
        self.assertIn("--require-no-extra-tool-text", command)

    def test_jina_mlx_support_command_uses_default_ssd_repo_dir_without_placeholder(self) -> None:
        item = candidate(
            id="jinaai/jina-embeddings-v5-omni-small-text-matching-mlx",
            family="jina",
            role="retrieval",
            environment="mac-mlx",
            first_runtime="Jina MLX embedding smoke",
            notes="Jina MLX text-matching support lane",
        )

        command = next_command(item, "support-model-proof")

        self.assertIn("scripts/run_jina_mlx_embedding_benchmark.py", command)
        self.assertIn("--task-type text-matching", command)
        self.assertIn("--local-files-only", command)
        self.assertIn("memory_retrieval_differentiation_suite.json", command)
        self.assertIn("default SSD repo-dir", command)
        self.assertNotIn("--repo-dir", command)
        self.assertNotIn("<repo-dir>", command)

    def test_jina_mlx_support_command_defaults_to_retrieval_task(self) -> None:
        item = candidate(
            id="jinaai/jina-embeddings-v5-omni-small-mlx",
            family="jina",
            role="retrieval",
            environment="mac-mlx",
            first_runtime="Jina MLX embedding smoke",
            notes="Jina MLX retrieval support lane",
        )

        command = next_command(item, "support-model-proof")

        self.assertIn("--task-type retrieval", command)
        self.assertNotIn("<repo-dir>", command)

    def test_sentence_transformers_support_command_installs_with_project_venv(self) -> None:
        item = candidate(
            id="BAAI/bge-m3",
            family="bge",
            role="retrieval",
            environment="mac-mlx",
            notes="embedding support lane",
        )

        command = next_command(item, "support-model-proof")

        self.assertIn("./.venv/bin/python -m pip install -r requirements-mem0-embeddings.txt", command)
        self.assertNotIn("\npython -m pip install", command)

    def test_runtime_support_upgrade_sorts_after_real_runtime_proofs(self) -> None:
        rows = build_queue(
            [
                candidate(id="blocked/runtime", environment="hf-transformers"),
                candidate(id="missing/artifact", environment="mac-mlx", feasibility="needs-runtime-proof"),
            ],
            [
                {
                    "project": "hermes",
                    "id": "blocked/runtime",
                    "coverage_state": "blocked",
                    "blocked_reason": "blocked by current local runtime support",
                },
                {
                    "project": "hermes",
                    "id": "missing/artifact",
                    "coverage_state": "blocked",
                    "blocked_reason": "blocked until runtime artifact/load proof exists",
                },
            ],
        )

        self.assertEqual(rows[0]["id"], "missing/artifact")
        self.assertEqual(rows[1]["lane"], "runtime-support-upgrade")

    def test_runtime_proofs_sort_by_acquisition_size_before_active_size(self) -> None:
        rows = build_queue(
            [
                candidate(id="huge/moe", parameters="80B total / 3B active", environment="hf-transformers"),
                candidate(id="small/dense", parameters="4B", environment="mac-mlx"),
            ],
            [
                {
                    "project": "hermes",
                    "id": "huge/moe",
                    "coverage_state": "blocked",
                    "blocked_reason": "blocked until runtime artifact/load proof exists",
                },
                {
                    "project": "hermes",
                    "id": "small/dense",
                    "coverage_state": "blocked",
                    "blocked_reason": "blocked until runtime artifact/load proof exists",
                },
            ],
        )

        self.assertEqual(rows[0]["id"], "small/dense")
        self.assertEqual(rows[1]["id"], "huge/moe")


if __name__ == "__main__":
    unittest.main()
