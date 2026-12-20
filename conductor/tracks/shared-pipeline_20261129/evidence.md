# Evidence and limitations

## Inspected baseline

- Hub main: efcc3bc63b9ed75e80c659ac3c81bf6e40b4fb5c.
- Gemma main: 9bbcd5203513a07c1947174c98f79bbe981ae4e3.
- LFM2 main: 84191d4cdb09bde28abbad3a691a5db962f4a959.
- Hub PR #9 and both lab PRs #5 own offline-ai-security.yml only.
  Gemma PR #7 owns CONTRIBUTING.md. This track changes neither file/lane.
- No checked-in hook directory or pre-commit config was found in the three
  current trees. CONDUCTOR, workflows, maintenance and LFM contribution guidance
  were read. Native/required checks are not waived for merge.

## Initial local checks, before environment loss

Python 3.12.14: 7 offline tests passed against the canonical modules and both lab
candidate entrypoints. Cases asserted actual synthetic file output, error exits,
config paths with native imports explicitly blocked, mock-only download roots
and launcher cwd/env/argv/exit propagation. No network, dataset, model, adapter
or native training operation was performed by these tests.

The Conductor registry consistency check passed before and after the initial
track addition. A local wheel build succeeded, but standalone installation and
the final clean-wheel content check were not completed.

The prescribed ./.venv/bin/python scripts/validate_readiness.py could not start
because .venv/bin/python was absent (exit 127). A system-Python fallback failed
(exit 1): missing MLX/other runtime dependencies, uninitialized submodules and
external PortableSSD benchmark/evidence files. That validator also regenerated
cloud reports; none of those outputs is included in this candidate tree.

## Exact remote candidate remains untested

The execution workspace subsequently became unavailable. The remote candidate
was reconstructed from the exact GitHub source blobs and the recorded patch via
ordinary source tree/commit operations. The unavailable local filesystem
prevented a byte-for-byte comparison with the earlier tested worktree. The
earlier passing tests therefore do not establish final-head equivalence.

Fresh execution of the committed suite, installed-wheel checks, independent
review, hosted/native qualification and source-licence decisions remain explicit
gates. No passing hosted CI or native performance claim is made.

## Independent source review correction

Review of remote commit 3908df560e583b2d022d287f526873b9c75b85cd identified an
introduced standalone-environment risk: the downloader's literal python3 child
could select an interpreter without the installed shared package. The candidate
now quotes sys.executable for that child and adds an actual synthetic builder
case with an unusable PATH python3. This new eighth test has not been executed
because the workspace is unavailable. A fresh eight-test run remains required.

## Restored-runtime qualification receipt

The runtime was restored. The earlier outage-related execution gaps are
superseded by this receipt for the exact source revisions below:

- Hub source: `908316bcd467ecec59ae35a1cc974cdf1b50a7fb`.
- Gemma consumer: `059e64501cad6a03ce80fc19bd16557da48f1130`.
- LFM2 consumer: `563cc244647c3e8c7afb3e03567809fa06554629`.

Detached worktrees were created from these remote commits, separately from the
old uncommitted local implementation. On Python 3.12.14, the committed eight-test
suite passed with both exact lab paths in HERMES_PIPELINE_LABS. This includes
the real synthetic builder with an unusable PATH python3. The Conductor registry
consistency check and git diff whitespace check passed.

A clean wheel built with --no-deps --no-build-isolation. SHA256:
`2c22f3f6f5fd818e12098f5a855b752a53920e5765b76459fb50b8d6214b9d50`.
Inspection found exactly seven source/provenance files and four dist-info files;
no shell launcher, dataset, model, benchmark input or other asset was included.
The wheel was explicitly installed in a new isolated venv with its declared
dependencies (PyYAML 6.0.4 and requests 2.34.2).

From a separate temporary working directory, Python -I and no PYTHONPATH, 17
checks passed: installed module location; both consumers' actual split output,
deduplication and validation alias; missing-input exit 1; train dry-run cwd
resolution and required-config exit 2; compare dry-run; stub bakeoff output;
downloader help and invalid-profile exit 2. The package resolved from the venv's
site-packages, not the source checkout. These checks did not execute a dataset
download, model load, inference or training operation.

Independent review inspected the three exact remote source revisions, verified
unchanged canonical blobs, wrappers, immutable pins, package allowlist and
boundaries, and found no remaining introduced source blocker after the child
interpreter correction. This is source review and local offline qualification,
not hosted native or model-quality acceptance.

This evidence update changes only Conductor documentation. Consumer source
dependencies remain pinned to the tested hub revision; accepted gitlinks stay
unchanged. Apple Silicon/native readiness and receiving evaluation, hosted
contract CI/release ownership, source-licence publication decisions and any
future GUI-action parity acceptance remain open.

The hub and LFM2 Conductor consistency checks pass. Gemma has an unchanged
pre-existing registry inconsistency in qwen3-smoke_20260520: three unchecked
health/readiness items under a completed track. It reproduces against original
main Conductor files. That owner's records are not modified, and the failure
remains explicitly held for integration.
