# Shared Hermes pipeline source

Five Python helpers and one hub launcher replace byte-identical implementations
in the Gemma and LFM2 labs. Exact original commits, hashes and the source-licence
gap are recorded in [PROVENANCE.json](PROVENANCE.json). Model configs,
evaluate.py, exports, datasets, model weights and benchmark evidence remain
with their current owners. No licence or publication right is asserted.

## Installation and commands

Nested lab launchers use this hub's exact source and existing scripts/env.sh,
enter the lab root and preserve PYTHON, config and extra arguments. The default
interpreter is the hub .venv/bin/python. A standalone checkout can set
HERMES_HUB_ROOT explicitly to a qualified hub checkout.

For direct Python commands, explicitly install the qualified source into the
chosen environment first:

```sh
python -m pip install --no-deps /path/to/qualified/hermes-training
cd /path/to/hermes-gemma-lab
python scripts/build_dataset.py --input-dir data/raw --output-dir data/splits --dedup
python scripts/train.py --config scripts/train_config.yaml --dry-run
```

Consumer candidates record an immutable hub archive in requirements-pipeline.txt.
Review its commit before explicitly running
`python -m pip install -r requirements-pipeline.txt`. Archive dependencies avoid
pip's Git-submodule initialization. Entry points never install or download a
missing dependency. PyYAML and requests are the existing non-native dependencies;
real training/comparison still need the qualified native MLX environment.

The wheel includes only the Python helper package and provenance. The shell
launcher runs from a hub checkout and is not an installed console entrypoint.
Dataset/model assets and benchmark inputs are excluded by the explicit package
allowlist; the final built-wheel contents must be verified before acceptance.

The original scripts/*.py commands and helper callables are retained through
compatibility modules. Relative paths retain their cwd semantics. The downloader
entrypoint passes the lab root explicitly; it does not write into site-packages.
Direct module invocation uses the cwd as its lab root and expects that lab's
scripts/build_dataset.py.

## Bounded behavior changes

- Training --help and --dry-run defer MLX imports. Real training still seeds MLX
  before model loading and preserves the existing numeric settings.
- Download root/argument quoting supports spaces and quotes in the lab path.
  The builder uses the running interpreter so an explicit standalone environment
  also resolves the installed shared package when PATH points elsewhere.
  Downloads occur only when the operator runs the download command.
- bakeoff.py still emits stub responses, not model-quality evidence.
- The downloader retains its original encoded os.system failure diagnostic and
  zero process exit after a failed builder. A new failure policy needs its own
  explicit behavior-change task.

## Validation and rollback

```sh
python -m unittest discover -s tests -p test_shared_pipeline.py -v
HERMES_PIPELINE_LABS=/path/to/gemma:/path/to/lfm2 \
  python -m unittest discover -s tests -p test_shared_pipeline.py -v
python scripts/check_conductor_track_consistency.py
```

Tests use temporary synthetic conversations and mocked downloads, covering
outputs, deduplication, validation alias, required arguments/errors, config
paths, download roots, and launcher cwd/env/argv/exit. The restored-runtime
receipt in the [Conductor track](../conductor/tracks/shared-pipeline_20261129/index.md)
records passing exact-source tests and isolated installed-wheel checks. Native
training/evaluation, hosted contract CI/release ownership, source-licence
publication decisions and future GUI-action acceptance remain open.

Accepted gitlinks are unchanged. Revert a consumer extraction commit or restore
the original six helper blobs from the provenance receipt to roll back; no
dataset or adapter transformation is required.
