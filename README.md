# Hermes Training Hub

Bleeding-edge model lab for adapting, benchmarking, packaging, and publishing Hermes-agent models across local and cloud-assisted platform lanes.

The MacBook Pro M1 Max/MLX setup is the first constrained local lane, not the product boundary. The hub is intentionally platform- and runtime-aware:

- **Train locally where realistic:** MLX LoRA on Apple Silicon.
- **Scale when useful:** Azure GPU for benchmarks, teacher/evaluator runs, and selected larger experiments after preflight.
- **Serve fast on Mac:** MLX runtime or Ollama's experimental safetensors/MLX path when the local Ollama build supports it.
- **Serve broadly:** GGUF export for Ollama and LM Studio.
- **Avoid format lock-in:** GGUF is a portability/runtime lane, while MLX, safetensors/PEFT, Unsloth, LEAP/LFM, KTransformers, and native recurrent/SSM/BitNet runtimes stay first-class when they are the stronger path.
- **Explore specialist runtimes:** KTransformers, RWKV7, BitNet, Mamba-family SSMs, and experimental recursive checkpoints only after runtime proof.
- **Use with Hermes:** prefer `ollama launch hermes`, which configures Hermes against Ollama's OpenAI-compatible endpoint.
- **Publish:** GitHub for code, Hugging Face for datasets/adapters/model cards.

## Current Tracks

```
hermes-training/
├── gemma4/          -> Gemma/Gemma4-family LoRA track
├── lfm2/            -> LFM/LFM2/Ministral experimental track
├── mem0/            -> mem0 extraction, memory retrieval, and embedding adaptation track
└── ollama-pack/     -> Ollama and GGUF packaging scripts
```

The nested track directories are separate Git repos. The hub is the orchestrator and should either keep them as documented external repos or convert them to real submodules before relying on `git submodule`.

Conductor planning now lives in structured `conductor/` directories:

- Hub: [conductor/index.md](./conductor/index.md)
- Health target: [conductor/health-score.md](./conductor/health-score.md)
- LFM track: [lfm2/conductor/index.md](./lfm2/conductor/index.md)
- Gemma/Qwen/Hermes track: [gemma4/conductor/index.md](./gemma4/conductor/index.md)
- mem0 memory and embedding track: [mem0/README.md](./mem0/README.md)
- Runtime track: [ollama-pack/conductor/index.md](./ollama-pack/conductor/index.md)

## Priority Roadmap

| Priority | Family | Candidate | Why | Preferred runtime |
|---|---|---|---|---|
| 1 | LFM | `LiquidAI/LFM2.5-8B-A1B` | New edge-agent MoE release; 8B total / 1B active, 128K context, explicit tool-calling focus | MLX, llama.cpp/GGUF, ONNX, LEAP |
| 2 | Gemma | `google/gemma-4-E4B-it-qat-q4_0-gguf`, `google/gemma-4-12B-it-qat-q4_0-gguf`, `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` | New QAT GGUF family; E4B/12B are better first Mac proofs than 26B/31B | llama.cpp, LM Studio, Ollama |
| 3 | MiniCPM | `openbmb/MiniCPM5-1B`, `openbmb/MiniCPM5-1B-GGUF`, `openbmb/MiniCPM5-1B-MLX` | Top tiny-model discovery result; low-risk fast Mac runtime lane | MLX, GGUF, Transformers |
| 4 | Qwen | `Qwen/Qwen3.6-35B-A3B` | Current official open-weight frontier Qwen baseline; 35B total, 3B active | KTransformers, Ollama/LM Studio GGUF, Transformers |
| 5 | Hermes | `NousResearch/Hermes-4-14B`, `NousResearch/Hermes-4.3-36B` | Hermes-aligned baselines; no newer official Hermes generation verified | Ollama/LM Studio GGUF, Transformers |
| 6 | Qwen small | `Qwen/Qwen3-4B-MLX-4bit` | Current strict Hermes tool-call adapter base that fits 32GB comfortably | MLX, Ollama experimental, GGUF |
| 7 | Specialist runtime | `Qwen/Qwen3-Coder-Next`, `Qwen/Qwen3-VL-8B-Instruct-GGUF`, `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4`, `microsoft/bitnet-b1.58-2B-4T-gguf`, Qwen3-Next, Mamba-3, `BlinkDL/rwkv7-g1`, `mit-oasys/rlm-qwen3-8b-v0.1` | Hybrid/subquadratic/multimodal/NVIDIA/ternary/recurrent/recursive architecture experiments | Experimental; validate runtime support first |

See [PROJECT_LAYOUT.md](./PROJECT_LAYOUT.md) for the high-level lane map, [PLATFORM_LANES.md](./PLATFORM_LANES.md) for the platform abstraction, [RUNTIME_FORMAT_LANES.yaml](./RUNTIME_FORMAT_LANES.yaml) for the format/runtime ladder, [MODEL_CANDIDATES.yaml](./MODEL_CANDIDATES.yaml) for the machine-readable Hermes/chat radar, [mem0/MODEL_CANDIDATES.yaml](./mem0/MODEL_CANDIDATES.yaml) for memory/extraction/embedding candidates, [FUTURE_MODELS.md](./FUTURE_MODELS.md) for model notes, [FRAMEWORKS.md](./FRAMEWORKS.md) for framework choices, [AZURE_SCALEOUT.md](./AZURE_SCALEOUT.md) and [COLAB_SCALEOUT.md](./COLAB_SCALEOUT.md) for cloud/burst acceleration, and [RUNTIME_TARGETS.md](./RUNTIME_TARGETS.md) plus [mem0/RUNTIME_TARGETS.md](./mem0/RUNTIME_TARGETS.md) for runtime rules.

The remaining work is now split into parallel Conductor lanes in [PARALLEL_ROADMAP.md](./PARALLEL_ROADMAP.md). The current model-release scan is recorded at [reports/model-radar/current-release-scan-20260524.md](./reports/model-radar/current-release-scan-20260524.md).

Use [reports/runtime/runtime-format-lane-proof-manifest-20260524.md](./reports/runtime/runtime-format-lane-proof-manifest-20260524.md) and `scripts/create_runtime_format_lane_card.py` when starting a new non-GGUF or GGUF proof. Generated proof cards default to `/Volumes/PortableSSD/hermes-evals/runtime-format-lanes/`.
The first executable proof queue is tracked in [RUNTIME_FORMAT_PROOF_QUEUE.yaml](./RUNTIME_FORMAT_PROOF_QUEUE.yaml) and can be materialized with `scripts/create_runtime_format_proof_queue.py`.

Use [BENCHMARKING_PLAN.md](./BENCHMARKING_PLAN.md) to decide whether an adapter is actually better than the base model. Use [mem0/BENCHMARKS.md](./mem0/BENCHMARKS.md) for memory, embedding, retrieval, and reranking benchmarks. Use [STANDARD_BENCHMARKS.md](./STANDARD_BENCHMARKS.md) for standardized benchmarks that should accompany GitHub/Hugging Face publication. Use [DOCUMENTATION_PLAN.md](./DOCUMENTATION_PLAN.md) before publishing adapters or datasets. Use [APPLICATIONS.md](./APPLICATIONS.md) to decide which model family fits each downstream use.

## Pipeline

Each model track should follow the same promotion gates:

```
dataset profile -> smoke train -> eval -> publish adapter -> package runtime -> Hermes validation
```

Recommended dataset profiles:

| Profile | Use | Approx size |
|---|---|---|
| `smoke` | Validate downloader, tokenizer, trainer, export | 500-1,000 conversations |
| `pilot` | First meaningful behavior check | 10k-25k conversations |
| `full` | Publishable adapter candidate | 50k-150k conversations |

Current checked-in data is smoke-test scale, not a publishable fine-tune.

mem0 and embedding work uses a related but separate promotion pipeline:

```
candidate model -> isolated collection/index -> add/search smoke -> recency and distractor eval -> latency check -> runtime card -> optional default promotion
```

The current mem0 default remains `nomic-embed-text:latest` with Qdrant collection `mem0_nomic_768`; new embedding models must use a separate collection when dimensions or index shape differ.

## Environment

Use a Python 3.11+ virtual environment with MLX tooling:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -r requirements.txt
```

Keep model caches off the internal disk:

```bash
source scripts/env.sh
```

`scripts/env.sh` defaults `HF_HOME`, `HF_HUB_CACHE`, `TMPDIR`, `XDG_CACHE_HOME`, and `PIP_CACHE_DIR` to `/Volumes/PortableSSD` when that volume is present. Override `HERMES_STORAGE_ROOT` for a different external disk.

## Running a Track

Example:

```bash
./lfm2/scripts/run_train.sh scripts/train_config.lfm25-1.2b-instruct.smoke.yaml
./gemma4/scripts/run_train.sh scripts/train_config.qwen3-4b.smoke.yaml
```

The track launchers source the shared environment helper, accept extra `train.py` flags such as `--dry-run`, and keep paths relative to the repo location.

Current smoke proof:

- `LiquidAI/LFM2.5-1.2B-Instruct` completed a 10-iteration MLX LoRA smoke run on the M1 Max, saved adapters under `lfm2/experiments/lfm25-1.2b-instruct-smoke/lora_adapter`, and peaked at about 3.6 GB.
- `Qwen/Qwen3-4B-MLX-4bit` is configured but its initial unauthenticated Hugging Face download stalled; retry with a valid `HF_TOKEN` or prefetch it before treating it as ready.

Audit dataset tokens:

```bash
source scripts/env.sh
HF_HUB_OFFLINE=1 ./.venv/bin/python scripts/dataset_token_audit.py \
  --model LiquidAI/LFM2.5-1.2B-Instruct \
  --data lfm2/data/splits
```

## Hermes Runtime Paths

Best default:

```bash
ollama launch hermes
```

Ollama's Hermes launcher configures Hermes to use the local Ollama OpenAI-compatible endpoint at `http://127.0.0.1:11434/v1`.

Fallbacks:

- MLX server: `mlx_lm.server --model <model-or-adapter>` then point Hermes at that OpenAI-compatible endpoint.
- Ollama GGUF: create a model from a `Modelfile`, then launch Hermes through Ollama.
- LM Studio: load the GGUF and point Hermes at LM Studio's OpenAI-compatible local server.
- Normalizing proxy: for Qwen-family outputs, point Hermes at `http://127.0.0.1:8099/v1` after starting `scripts/openai_normalizing_proxy.py` in front of Ollama, MLX server, or LM Studio. The proxy removes only empty leading `<think></think>` wrappers and rejects streaming responses.

## Publication Status

The hub GitHub repo is public. Track repos such as `hermes-gemma-lab`,
`hermes-lfm2-lab`, and `hermes-ollama-pack` may remain private while their
artifacts are still experimental. Hugging Face repos should be created only
after adapters or datasets have complete cards and approval records.

Adapter publication also requires a strict `1.000` pass on the held-out local tool-call suite at `benchmarks/tool_call_local/heldout_suite.json`. The mirrored suite at `benchmarks/tool_call_local/suite.json` overlaps the current strict seed and is only a regression check.

Current public strict-gate adapter: `qwen3-4b-strict-toolcall-v4-targeted` passes the held-out suite at `1.000` when run with `/no_think` and assistant prefill `<think>\n\n</think>\n\n`. See [`reports/publication/qwen3-4b-strict-toolcall-v4-targeted/run-card.md`](./reports/publication/qwen3-4b-strict-toolcall-v4-targeted/run-card.md). Public Hugging Face adapter repo: `https://huggingface.co/edithatogo/qwen3-4b-hermes-lora`. Public dataset publication remains separate and is not approved by this adapter release.

Do not promote the follow-on `qwen3-4b-strict-toolcall-v5-pilot-polish` adapter. It improved the local BFCL-style pilot to `1.000`, but held-out strict local tool-call pass rate regressed to `0.875`; its negative result is recorded in [`reports/publication/qwen3-4b-strict-toolcall-v5-pilot-polish/run-card.md`](./reports/publication/qwen3-4b-strict-toolcall-v5-pilot-polish/run-card.md).

Current and planned Hugging Face repos:

| Repo | Contents | Status |
|---|---|---|
| `edithatogo/qwen3-4b-hermes-lora` | Qwen3 LoRA adapter | public experimental adapter |
| `edithatogo/hermes-training-data` | Shared JSONL train/val/test dataset | blocked pending separate approval |
| `edithatogo/gemma4-e4b-hermes-lora` | Gemma-family LoRA adapter | planned |
| `edithatogo/lfm2-8b-hermes-lora` | LFM2 LoRA adapter | planned |
| `edithatogo/ministral-8b-hermes-lora` | Ministral LoRA adapter | planned |

## Maintenance

```bash
scripts/repo_status.sh
./.venv/bin/python scripts/validate_readiness.py
./scripts/check_storage_layout.py --root /Volumes/PortableSSD
PYTHONPATH=. python3 -m unittest discover -s tests
python3 scripts/check_model_candidates.py
python3 scripts/check_mem0_model_candidates.py
```

See [REPO_MAINTENANCE.md](./REPO_MAINTENANCE.md) before committing or publishing.

## Shared training helper candidate

The [source-only pipeline package](hermes_pipeline/README.md) centralizes identical
Gemma/LFM2 helpers. Its [Conductor track](conductor/tracks/shared-pipeline_20261129/index.md)
records provenance, standalone installation, CLI contracts and remaining qualification.
Accepted submodule pins are unchanged.
