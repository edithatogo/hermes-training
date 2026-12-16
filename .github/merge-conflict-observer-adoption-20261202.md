# Source-only merge-conflict observer adoption

## Scope and source

This caller applies to `edithatogo/hermes-training` on `main`, starting from commit
`efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c` (tree `739d285480617b7b1eb258837e61194eb4abb027`).
This is the repositories-with-other-open-PRs rollout cohort; that retained census
classification is not a fresh assertion that every current PR is conflict-free.

This is a scoped repository-infrastructure adoption plan, not a model-training, runtime-promotion or track-completion claim. The health target remains at least 9.5/10; current model/project health is not assessed here. Existing plans, registry status and source/data/adapter ownership remain authoritative. Active PR #13 owns the shared-pipeline implementation, hub README/HANDOFF and Conductor index/registry. This addition preserves that lane, submodule pointers and PRs #7/#9/#12. Each nested repository remains independently adopted; this caller does not enroll or update nested pointers, configure a computer, acquire credentials or start model/cloud work.

Both the reusable workflow reference and `standards_revision` select
`edithatogo/repository-standards@815472862ddc38564816363f1d7d98a9a83306dd`.
The selected `.github/workflows/reusable-merge-conflict-reconcile.yml` has Git blob
`8f05c4e0f48445c1c45da0027a9f3541a2dd49f2` and SHA-256
`6d88a693cd681cbe03b426679deb68c1b780948c87e8467931eca636a46c90a4`.

The caller grants only `contents: read` and `pull-requests: read`, with no local
checkout or steps and no inherited secrets. The shared job checks out its fixed
central source with credential persistence disabled. It may acquire bounded
public Git objects and construct at most two isolated proposals per invocation;
its actual job timeout is 12 minutes. Repository/PR writes, merges, model
execution and automatic acceptance are not authorized.

PR events, pushes to the actual default branch, eligible workflow wake-ups,
daily checks and manual invocation request reconciliation. The self-loop guard
excludes the three central reconciliation workflow names. Serial GitHub
concurrency may coalesce pending events; it does not guarantee an independent
run for every event.

## Ownership and qualification

The complete current open-PR file lists were checked: #13 (`91f9c31ff056`), #12 (`08d6ccf1a005`), #9 (`39de4e0251e5`), #7 (`96839ad6df5b`).
Neither new path overlaps those PRs. Existing workflow/native source, settings, gates and gitlink pointers are preserved.
An append-only HANDOFF.md observation is included as a draft shared-change
proposal for active PR #13, as required by REPO_MAINTENANCE.md.

The proposed caller passed actionlint 1.7.12 and Zizmor 1.31.1 with
`--offline --persona pedantic`. Exact canonical source/caller checks and 16
negative controls rejected altered source refs/inputs, write permissions,
inherited secrets, caller execution, unbounded timeouts, weakened serialization
or event guards, wrong branches, duplicate YAML keys and unsafe shared checkout
settings. The actual shared source bytes and 12-minute bound were verified.
The two new files and append-only shared handoff diff are checked before handoff.

The existing hub track-consistency checker passes against this source. Full scripts/validate_readiness.py spans configured nested repositories, MLX imports, local artifact/evaluation receipts and storage checks; that complete native readiness gate was not executed or claimed in this isolated source-only preparation. Model/platform/cloud/rights and health gates remain unchanged. The proposed caller must pass current repository checks and applicable hub qualification before integration; receiving-main operation remains unevidenced.

## Integration

- [x] Prepare the reviewable caller and source qualification evidence.
- [ ] Recheck the current base, path ownership and applicable checks on the published PR.
- [ ] Integrate through the normal repository process after required checks pass.
- [ ] Observe a receiving-default-branch run before reporting deployment complete.

Rollback removes this new caller. No installation on a user computer or upstream
fork is implied. Existing application, data, release and security owners retain
their authority.

## Applicable source context

[README.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/README.md)

[CONDUCTOR.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/CONDUCTOR.md)

[conductor/workflow.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/conductor/workflow.md)

[conductor/tracks.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/conductor/tracks.md)

[conductor/contracts.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/conductor/contracts.md)

[conductor/health-score.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/conductor/health-score.md)

[.github/pull_request_template.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/.github/pull_request_template.md)

Additional applicable context: [REPO_MAINTENANCE.md](https://github.com/edithatogo/hermes-training/blob/efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c/REPO_MAINTENANCE.md).
