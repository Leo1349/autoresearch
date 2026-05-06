# AGENTS.md

This file is a template for `run-experiment` and remote deployment tooling.
Replace every `TODO` with real values before attempting remote runs.

## Remote Server

- `ssh_alias`: `ssh -p 35435 root@connect.cqa1.seetacloud.com`
- `remote_host`: `connect.cqa1.seetacloud.com`
- `remote_port`: `35435`
- `remote_user`: `root`
- `remote_code_dir`: `/root/autodl-tmp/Auto-claude-code-research-in-sleep`
- `remote_conda_hook`: `/root/miniconda3/bin/conda`
- `remote_env_name`: `base`
- `gpu_count`: `1`
- `gpu_type`: `RTX 4090`
- `vram_per_gpu_gb`: `24`
- `dataset_cache_dir`: `/root/autodl-tmp/dataset_cache`
- `hf_cache_dir`: `/root/autodl-tmp/hf_cache`
- `hf_endpoint`: `https://hf-mirror.com`
- `code_sync`: `rsync`
- `wandb`: `false`
- `wandb_project`: `not_applicable`
- `wandb_entity`: `not_applicable`

## Local Environment

- `python`: no verified fixed local interpreter; `E:\anaconda3\python.exe` is absent in this checkout's current Windows environment. Create a fresh environment from `environment.yml` and use that interpreter for reproducible runs.
- `platform`: `Windows`
- `repo_root`: `e:\\Auto-claude-code-research-in-sleep`
- `recommended_env`: `conda env create -f environment.yml`
- `pip_fallback`: `python -m pip install -r requirements.txt`

## Known Remote Base Image

- `image`: `Miniconda / conda3 / Python 3.10 / Ubuntu 22.04 / CUDA 11.8`

## Remote Expectations

- Keep `eco_thinker/` and `research/` in sync with the remote code directory; also sync `tools/` when that directory is present in the local checkout.
- Do not sync dataset caches or checkpoints into the repository tree.
- Use smoke tests before any paper pilot.
- Treat `research/smoke_test_results.md` as tooling validation only.

## Notes

- This template intentionally contains no credentials.
- If the remote machine uses a different shell or conda setup, replace `remote_conda_hook` accordingly.
