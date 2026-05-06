# Reproducibility Notes

This file records the current local verification path and the remaining cleanup needed before an artifact release.

## Current Checks

- Core Python syntax check: `python -m compileall -q eco_thinker`
- Smoke imports: `eco_thinker.records`, `eco_thinker.selection`, `eco_thinker.parsers.numeric`, `eco_thinker.policies.structure_aware`, and `eco_thinker.policies.stub`
- Paper build: when the local `tools\tectonic\tectonic.exe` helper is present, run `..\tools\tectonic\tectonic.exe main.tex --keep-logs --keep-intermediates` from `paper\`; otherwise use an equivalent system Tectonic install.

## Local Python Status

The previously documented local interpreter, `E:\anaconda3\python.exe`, is not present on this machine. The existing `.venv` is not a trustworthy reproducibility target because its launcher still resolves to that missing interpreter. Do not use either path for artifact validation.

Use a fresh environment from `environment.yml` for local and remote reproducibility checks:

```powershell
conda env create -f environment.yml
conda activate eco-thinker
python -m compileall -q eco_thinker
python -m eco_thinker.scripts.check_stack
```

For pip-only local analysis, use `requirements.txt`. GPU experiments on the known CUDA 11.8 remote should prefer `environment.yml`, which pins `pytorch=2.3.1` with `pytorch-cuda=11.8`.

The current checkout does not contain a top-level `tools\` directory. Any release checklist entry or remote sync script that references `tools\` should first confirm that the helper directory has been restored.

## Known Environment Note

MiKTeX `pdflatex` currently exits before TeX startup with status `0xC0000135` on this machine. Tectonic builds the paper successfully, but the MiKTeX installation should be repaired before final submission packaging if the submission workflow depends on `pdflatex`.

## Before Artifact Release

- Build a fresh environment from `environment.yml` or `requirements.txt`; do not release artifacts validated only with the broken `.venv` or the missing `E:\anaconda3\python.exe` path.
- Record `python --version`, `pip freeze`, GPU name, CUDA availability, and the active environment path in the release manifest.
- Run `python -m compileall -q eco_thinker` and the relevant smoke/import checks before packaging.
- Run `python -m eco_thinker.scripts.check_stack` before remote or GPU-backed paper pilots.
- Keep dataset caches, Hugging Face caches, checkpoints, and generated scratch files outside the repository tree.
- Exclude local paper backup directories such as `paper-backup-*` and `paper/sections.pre_round*_backup_*` from release artifacts.
- Archive exact result manifests used by each paper table and figure.
- Reconcile stale TODO or pending rows in `research/EXPERIMENT_TRACKER.md` with the final claimed experiment set.
