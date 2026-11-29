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
