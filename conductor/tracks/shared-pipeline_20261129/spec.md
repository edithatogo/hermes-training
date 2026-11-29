# Shared source helpers, separate model consumers

## Decision

User-authorized implementation follows the consolidation assessment. At Gemma
9bbcd5203513a07c1947174c98f79bbe981ae4e3 and LFM2
84191d4cdb09bde28abbad3a691a5db962f4a959, six helpers are identical (828 lines per
lab). Exact original blobs and SHA256 hashes are in the
[provenance receipt](../../../hermes_pipeline/PROVENANCE.json).

| Option | Decision and trade-off |
| --- | --- |
| Full merge | Hold: would combine histories, data/runtime boundaries and release ownership without further demonstrated savings. |
| Shared dependency | Selected review candidate: existing hub owns five source modules and a launcher; labs retain entrypoints and exact dependency revisions. |
| Keep separate | Retain model configs, evaluation, adapter/export conventions, data and their Conductor owners. Ollama pack has a distinct runtime/Modelfile role. |
| Retire duplicate | Replace only the duplicated implementation in candidate branches. Neither lab is retired or archived. |

## Boundaries and ownership

The inspected repositories are public; the inspected hub and labs have no root
source licence. Preserve provenance and make no new licence assertion. Registry
publication and broader source redistribution require the owner's source-licence
decision. Dataset/model terms and publication rights remain separate; no such
assets or permissions are moved.

Hub maintainers own shared source and offline contract tests. Each lab owner
qualifies compatibility, native results and its accepted revision. Hosted
workflows currently provide privacy scanning, not native pipeline qualification.
A hosted contract-test job needs a separate reviewed workflow change; no
workflow or release is added here. Do not label local test evidence as hosted CI.

Hub gitlinks remain Gemma ea90718581e187f5e0346dd56873f0d1621d118b,
LFM2 d6a3fc72775871b769160198628c46df266461d1 and Ollama
c740e96cb1c6b0fe6be74339c5d9453672df22d5. A consumer dependency pinned to a hub
candidate is a review input, not accepted gitlink promotion.

## GUI to CLI acceptance

Every GUI action must have an operable CLI command with the same authorization,
validation and result. A Python/HTTP API or GUI test harness alone is
insufficient. The checked tracked sources contain command-driven scripts, not an
owned interactive product GUI. compare.py emits a static HTML report through
its CLI; viewing that report adds no mutable application action.

| Action | Current CLI evidence | Acceptance |
| --- | --- | --- |
| Training config and launch | scripts/train.py --config … [--dry-run]; scripts/run_train.sh [CONFIG] [ARGS] | Preserve config, cwd, env and exit contracts; native run remains required. |
| Dataset build/download | scripts/build_dataset.py; scripts/download_hermes_dataset.py | Preserve lab roots, split bytes and existing errors; downloads/rights remain explicit. |
| Comparison report/export | scripts/compare.py --base-model … --ft-model … --prompts … --output … | CLI creates HTML; actual inference remains native qualification. |
| Bakeoff output | scripts/bakeoff.py --prompts … --models … --output … | Stub output cannot establish model quality. |
| Evaluation and packaging | Separate evaluate.py, export scripts and Ollama pack | Preserve distinct APIs and receiving owners. |
| Future GUI settings, edits, approvals, export, recovery | No matching owned GUI observed in checked source trees | Inventory every control, actual CLI command/flags, output/exit contract and action test before release. Any uncovered action blocks parity acceptance. |

## Cost and rollback

Costs: one shared package, explicit standalone installation/pins, and
cross-consumer qualification. Savings: one implementation copy (828 lines)
removed and one place for fixes. Original blobs and commit ancestry remain;
reverting a consumer extraction restores its direct scripts without moving data
or adapters. Synthetic tests cannot establish numerical/model parity.
