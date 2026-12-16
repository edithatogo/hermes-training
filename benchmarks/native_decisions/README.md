# Native tool-plan development diagnostic

This adapter projects the existing three-case BFCL-style development pilot onto
native choice decisions. It selects a permitted tool plan, including an explicit
escalate option. It never calls a tool, generates arguments, or measures official
BFCL/tool-call generation performance. The source fixture is preserved and bound
by its exact commit, Git blob and SHA-256 in tool_selection_protocol.json.

All three requested models use the same state, questions and options. The one
multi-tool case offers the allowed tool combinations as distinct choices.
Labels are derived from the existing pilot and frozen explicitly; no independent
holdout or clinical qualification is claimed. The comparator always escalates.

## Current execution policy — 16 December 2026

The current Mammoth 27B, Elephant 9B and Nemotron 3.5 Decision 8B task uses
**only free public runners**, under the
[shared execution policy](https://github.com/edithatogo/models_lang/blob/main/docs/free-public-decision-runners.md).
Run export, preflight and replay checks on this public repository's standard
GitHub-hosted CPU workflow. Native observations require the separately bounded
free public operator admitted by that policy; the generic shared recorder's
loopback live mode is not this task's dispatch route. Centrally retained public
ZeroGPU observations remain separate from this consumer's results.

If suitable free GPU hardware, memory or quota is unavailable, retain a deferred
outcome with the exact candidate/checkpoint, source, protocol, fixture and
request identities, the planned case denominator and the resource/quota reason.
Preserve actual partial responses and failures; distinguish unattempted calls
from calls whose outcome is unknown. Do not label deferred or replay evidence
as fresh inference. There is no fallback to paid Jobs, larger billed runners,
paid provider aliases, private/self-hosted runners or local model execution.

This is a current orchestration restriction. Existing frozen protocols, fixtures,
request hashes, shared contract pins and historical experiments remain intact.
Source, rights, runtime and task-qualification gates still apply.

## Export and record

The existing public [CPU workflow](../../.github/workflows/decision-model-candidates.yml)
checks all candidate exports and a representative Elephant preflight. These are
its offline steps, using the existing optional dependency:

    python -m pip install -r requirements-decision-trials.txt
    python scripts/native_decision_trial.py export --model baselabs/elephant-1 --output bundle.json
    python -m models_lang_decisions.runner --bundle bundle.json --output preflight.json

The shared package is pinned to models_lang commit
ae72bcc2c39e2ea91319af5b11e29d69547ec987 (merged PR #17). Repeat export for
baselabs/mammoth-1 or nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16.

For any separately admitted free public native trial, retain exact
asset/runtime/licence/hardware evidence and check the complete tokenizer input
against the 4,096-token protocol limit before calls. The commands above do not
launch that trial.

## Score a saved run

    python scripts/native_decision_trial.py score --bundle bundle.json --run native-run.json --output scores.json

The CLI verifies the actual bundle-file SHA against run provenance, validates
the full ordered record set through the shared parser, and rebuilds the frozen
task bundle before scoring, then records exact bundle and saved-run file hashes.
It rejects preflight as measurement. Source execution flags are carried separately;
the scorer itself always records zero new requests and no inference execution.
Replay remains explicitly replay and cannot establish newly executed inference.

The report preserves every case, missing/error records, probability inventories,
provider confidence and actual runtime usage counters. Nonzero native output
counters are not rewritten or treated as proof of generated prose.

Plan accuracy is reported both over all three cases and over valid responses.
Brier and clipped log loss use valid responses only; their denominator is explicit.
Coverage is the fraction selecting a tool plan rather than escalate.
Selective error is the error fraction among selected tool plans.
An unsupported-plan error is any tool selection on the fixture's unsupported
request. A correct escalation is a correct class but is excluded from coverage.
The deterministic comparator's plan accuracy is one third with zero coverage.

These authored development cases check integration and decision semantics.
They do not establish robust calibration, held-out performance, argument
correctness, model promotion or production authority. The native trial track
remains open until those separate requirements are met.
