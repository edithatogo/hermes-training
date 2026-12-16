# Plan: Native Decision Model Trials

## Enrollment

- [x] Verify publisher checkpoint revisions, licences and native contracts.
- [x] Add the three research-runtime entries to the existing model radar.
- [x] Route System One entries into a dedicated decision proof queue with pins.
- [x] Add regressions against accidental chat and embedding routing.
- [x] Verify 22 focused offline tests, candidate schema, Conductor consistency,
  all-candidate coverage freshness and runtime action-queue freshness locally.
- [x] Record receiving CI for enrollment in merged PR #15.

## Current execution policy — 16 December 2026

Follow the [free public runner policy](https://github.com/edithatogo/models_lang/blob/main/docs/free-public-decision-runners.md)
for the three candidates in this track. Use the existing public
[CPU workflow](../../../.github/workflows/decision-model-candidates.yml) for
offline checks, all candidate exports and a representative Elephant preflight.
Native observations require the separately bounded free public operator
admitted by the shared policy. The prepared paid A100 plan is cancelled; no Job
was launched. Generic loopback live commands are not this task's dispatch route.

When free GPU hardware, memory or quota is unavailable, record a deferred
outcome with the immutable candidate, source, protocol, fixture and request
identities and full planned denominator. Retain actual partial responses,
failures and unknown outcomes. Do not substitute paid/local/private runners,
different weights or precision, or extra inference retries. The frozen
development protocol, shared package pin and historical experiments stay intact.

## Native runtime proof

- [ ] Prepare reviewed exact asset/runtime manifests on suitable CUDA hardware.
- [ ] Run a bounded native choice/noul/score canary and retain all outcomes.
- [ ] Compare deterministic and existing model baselines on frozen held-out tasks.
- [ ] Record review, calibration, resource limits and a promotion decision.

## Invocation requirements

Base Labs' publisher route is OneJev commit
`81ce62f1597c91e46767d4d02d6ac2e18534fe94` with the checkpoint's `serve.patch`,
PyTorch 2.8/CUDA 12.8 image and supplied constraints. Preserve native decision
attention/readouts. Weights alone are about 54.71 GB for Mammoth and 18.82 GB for
Elephant, with additional runtime memory required.

NVIDIA BF16 uses the native decision pipeline on Ampere or newer hardware and
needs about 17 GB for weights plus overhead. Start with
`state_sees_own_question`; the throughput layout is a separate experiment.
Review custom runtime code at its exact revision. The model limit is 131,072
tokens per read. Start with a shared 4,096-token text trial cap and respect lower
serving limits. NVFP4 requires a separate precision/hardware qualification.

Use `/v1/systemone` requests with `state` and named `questions`. SGLang
`/v1/decisions` has a different schema. Ordinary chat completions and generation
pilots do not establish native decision behavior.

Base Labs' hosted identifiers are
`decision-models/baseten-mammoth-27b-latest` and
`decision-models/baseten-elephant-9b-latest` at
`https://inference.baseten.co/v1/systemone`. They are mutable provider aliases,
separate from local checkpoint revisions. These identifiers are source context,
not an approved execution route for the current free-public-only task.

## Public CPU preflight route

The existing workflow can be dispatched without loading model weights:

```bash
gh workflow run decision-model-candidates.yml --repo edithatogo/hermes-training --ref main
```

The generated queue performs no inference. The central `models_lang` planner
resolves cross-repository candidates and task owners. Native inference follows
the current free public runner policy and runtime-specific canary requirements
above. The existing generic specialist
preflight does not inspect these three models and is not used for their proof.
No Mac/MLX, Ollama, GGUF or free CPU-runner support is inferred.

## Validation scope

The focused offline checks pass in a standard Python environment with PyYAML.
The complete hub readiness check was also attempted; it remains unsuccessful
because this checkout lacks the existing MLX/runtime dependencies, child model
repositories and external storage artifacts required by other tracks. That
result is not evidence of model runtime readiness. Generated coverage reports
retain their original report identifiers and timestamps for deterministic
regeneration; the three additions remain explicitly blocked on native runtime
proof. No weights, inference or paid services were used during enrollment.

## 16 December 2026 — executable native consumer

The [tool-plan adapter](../../../benchmarks/native_decisions/README.md) reuses the existing three-case BFCL-style development fixture, frozen by SHA-256, with permitted tool plans and explicit escalation. Export and saved-run scoring use the pinned models_lang package from merged PR #17. Five behavioral tests cover all candidate exports, multi-tool choices, actual usage/confidence, error denominators, frozen inputs and bundle-file provenance. CI also exports an offline bundle and preflight. Actual native GPU inference and held-out acceptance remain open; these task projections do not measure generated tool-call arguments.
