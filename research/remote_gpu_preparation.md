# Remote GPU Preparation

**Project**: Shift-Aware Value-of-Compute Prediction for Robust Test-Time Compute Allocation  
**Date**: 2026-03-24  
**Scope**: remote GPU readiness only, not full experiment launch

## Goal

Prepare a remote machine so the project can run the first real pilot experiments for `S1`, `T1`, and `T4` after smoke tests pass locally.

## Prerequisites

Before any remote run, confirm:

- Python 3.10+ on the remote machine
- a CUDA-capable GPU with enough memory for the intended backbone
- `torch`, `transformers`, `datasets`, `accelerate`, and editable `lm_eval`
- access to the project code directory on the remote machine
- enough disk for model cache and dataset cache
- a working Hugging Face cache location

For the actual paper pilot, the intended backbones are `Llama-3-8B-Instruct` and `Qwen2.5-7B-Instruct`. This means the remote GPU must be sized for real 7B/8B inference, not just smoke tests.

## Required Server Info

Fill these fields in `AGENTS.md` before remote launch:

- `ssh_alias`: the SSH alias used by `ssh`
- `remote_host`: hostname or IP
- `remote_port`: SSH port if non-default
- `remote_user`: login user
- `remote_code_dir`: absolute path where this repo lives on the remote machine
- `remote_conda_hook`: command used to activate conda
- `remote_env_name`: conda environment name for experiments
- `gpu_count`: number of available GPUs
- `gpu_type`: example `A100`, `H100`, `4090`
- `vram_per_gpu_gb`: approximate VRAM per GPU
- `dataset_cache_dir`: absolute path for dataset cache
- `hf_cache_dir`: absolute path for Hugging Face cache
- `code_sync`: `rsync` or `git`
- `wandb`: `true` or `false`
- `wandb_project`: optional, only if `wandb=true`
- `wandb_entity`: optional, only if `wandb=true`

## Code Sync Expectations

Default expectation:

- sync only source files, scripts, configs, and experiment docs
- do not sync datasets, checkpoints, or large caches
- keep `third_party/` synced only if the remote machine does not already have the required checkout
- preserve local research docs and the `eco_thinker/` package structure

Recommended sync modes:

- `rsync` for quick one-off deployment
- `git` for repeatable multi-run deployment

If using `rsync`, keep the include set narrow:

- `eco_thinker/`
- `research/`
- `tools/`
- root `AGENTS.md`
- any small launcher scripts

## Dataset Cache Expectations

The remote machine should store cached datasets separately from code.

Recommended cache locations:

- `dataset_cache_dir`: a dedicated path on fast local SSD
- `hf_cache_dir`: a dedicated Hugging Face cache path

The remote cache should hold:

- `openai/gsm8k`
- `SaylorTwift/bbh`
- `HuggingFaceH4/MATH-500` or the configured MATH-500 source

Rules:

- do not place cache inside the git repo
- do not assume the cache is shared between machines
- expect the first download to be slow and the second to be much faster

## Smoke-Before-Pilot Order

Do not launch the paper pilot first. Use this order:

1. verify remote GPU visibility
2. verify Python environment and editable installs
3. verify dataset caches
4. rerun the local smoke protocol on the remote machine
5. run `R001` on `S1`
6. run `R002` on `T1`
7. run `R003` on `T4`
8. only then move to budget labeling and main pilot runs

The smoke step must stay explicitly separate from paper evidence.

## Concrete Commands

Recommended local preparation commands:

```powershell
python -m eco_thinker.scripts.check_stack
python -m eco_thinker.scripts.inspect_tasks
python -m eco_thinker.scripts.prepare_datasets --manifest-path research\dataset_manifest.json --cache-dir data\dataset_cache
```

Recommended remote bootstrap command after code sync:

```bash
bash tools/bootstrap_remote_research.sh /absolute/path/to/repo
```

Recommended first remote sanity command:

```bash
python -m eco_thinker.scripts.run_smoke --environment S1 --limit 1 --output-path research/smoke/R001-remote-smoke.jsonl
```

## Remote Run Preconditions

Remote launch is ready only if all of the following are true:

- `nvidia-smi` works on the remote machine
- the target conda environment can import `torch`
- `transformers`, `datasets`, `accelerate`, and `lm_eval` are importable
- `eco_thinker/scripts/check_stack.py` reports CUDA available on the remote machine
- `eco_thinker/scripts/inspect_tasks.py` confirms the custom tasks are visible
- the remote dataset cache exists and is writable
- the smoke runner completes on the remote machine

## Notes For The Pilot

When the remote machine is ready, the first paper-facing pilot should still be small:

- one backbone at a time
- one environment at a time
- limited sample count
- results saved to JSONL
- explicit seed logging

The purpose of this document is operational readiness, not scientific validation.
