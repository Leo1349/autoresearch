"""Phase D — Richer-policy empirical proof of Proposition 2 (Source Signal Collapse).

Trains a logistic-regression router on prompt-derived features for three source
configurations (S1-only, S2-only, S1+S2), reports 5-fold CV training stats, and
evaluates each fitted router on held-out target environments (T1, T2, T5, T7).

Outputs:
- richer_policy_results.csv  (per source_config x target row)
- richer_policy_predictions.jsonl  (per-example LR predictions on each target)
- richer_policy_cv_summary.json    (5-fold CV detail per source config)

Run:
  python run_richer_policy_lr.py
"""
from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold

# -----------------------------------------------------------------------------
# Paths
# -----------------------------------------------------------------------------
PROJECT_ROOT = Path(
    r"E:/Users/Administrator/Desktop/Auto-claude-code-research-in-sleep"
)
OUT_DIR = PROJECT_ROOT / "research" / "local_validation" / "2026-04-24_richer_policy_proof"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# S1 labels: merged 256-scale file (oracle b1 rate = 0.0703 = q_S1)
S1_LABELS = (
    PROJECT_ROOT
    / "research"
    / "local_validation"
    / "merged_labels_2026-03-30"
    / "s1_qwen25_7b_l256.labels.jsonl"
)
# S2 labels: 256-scale (oracle b1 rate = 0.4336 = q_S2)
S2_LABELS = (
    PROJECT_ROOT
    / "research"
    / "remote_runs"
    / "2026-03-25_pilot_s2_qwen25_7b_instruct_vote_l256"
    / "remote_pilot_s2_qwen25_7b_instruct_vote_l256.labels.jsonl"
)

# Target labels (held-out 4-target protocol). Use 256-scale merged variants.
TARGET_LABELS = {
    "T1": PROJECT_ROOT
    / "research"
    / "local_validation"
    / "merged_labels_2026-03-30"
    / "t1_qwen25_7b_l256.labels.jsonl",
    "T2": PROJECT_ROOT
    / "research"
    / "local_validation"
    / "merged_labels_2026-03-30"
    / "t2_qwen25_7b_l256.labels.jsonl",
    "T5": PROJECT_ROOT
    / "research"
    / "local_validation"
    / "merged_labels_2026-03-30"
    / "t5_qwen25_7b_l256.labels.jsonl",
    "T7": PROJECT_ROOT
    / "research"
    / "local_validation"
    / "merged_labels_2026-03-30"
    / "t7_mistral_7b_l256.labels.jsonl",
}

# Known q_S values from summary JSONs. These are also recomputed below.
Q_S_KNOWN = {"S1": 0.0703125, "S2": 0.43359375}


# -----------------------------------------------------------------------------
# Loading & feature engineering
# -----------------------------------------------------------------------------
def _read_jsonl(path: Path) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _index_raw_prompts(raw_paths: Iterable[Path]) -> Dict[Tuple[str, str, str], str]:
    """Build (source_file_str, example_id, environment) -> prompt mapping.

    Source-file is part of the key because the merged label files re-use the
    same `example_id` across two different doc_id ranges (l128 + l256-appendix),
    and these point to *different* GSM8K questions. Keying by source file
    preserves the 256 distinct samples per source.
    """
    index: Dict[Tuple[str, str, str], Tuple[str, str]] = {}
    for rp in raw_paths:
        if not rp.exists():
            continue
        rp_str = str(rp)
        for row in _read_jsonl(rp):
            ex = str(row.get("example_id", ""))
            env = str(row.get("environment", ""))
            key = (rp_str, ex, env)
            budget = str(row.get("budget", "")).strip().lower()
            prompt = str(row.get("prompt", "") or "")
            if not prompt or not ex:
                continue
            current = index.get(key)
            if current is None:
                index[key] = (budget, prompt)
            else:
                if current[0] != "b0" and budget == "b0":
                    index[key] = (budget, prompt)
    return {k: v[1] for k, v in index.items()}


def _extract_features(prompt: str) -> Dict[str, float]:
    """Return the four features required by the Phase D plan."""
    if prompt is None:
        prompt = ""
    n = len(prompt)
    digits = sum(1 for ch in prompt if ch.isdigit())
    tokens = prompt.split()
    lines = prompt.splitlines() or [prompt]
    return {
        "prompt_length": float(n),
        "line_count": float(len(lines)),
        "digit_density": float(digits) / float(n) if n > 0 else 0.0,
        "token_count": float(len(tokens)),
    }


def _load_dataset(
    label_path: Path,
    raw_paths: Iterable[Path],
    *,
    expected_env: str,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, List[Dict[str, Any]]]:
    """Return X, y, util_b0, util_b1, raw_records.

    y = 1 iff oracle_budget == 'b1' (i.e. b1 is the strict winner).
    """
    label_rows = _read_jsonl(label_path)
    prompt_index = _index_raw_prompts(raw_paths)

    feats: List[List[float]] = []
    y: List[int] = []
    u_b0: List[float] = []
    u_b1: List[float] = []
    keep_records: List[Dict[str, Any]] = []
    missing_prompt = 0
    seen_keys: set = set()
    for row in label_rows:
        ex_id = str(row.get("example_id", ""))
        env = str(row.get("environment", ""))
        if env != expected_env:
            continue
        # Source-file aware key: the merged label files contain two rows per
        # example_id (l128 + l256-appendix) which point to *different* GSM8K
        # questions. Treat each (source_file, example_id, env) as a distinct
        # sample to preserve all 256 examples per source.
        gk = row.get("group_keys") or {}
        src_file = str(gk.get("_source_file", "") or "")
        # If group_keys lacks the source_file, fall back to the metadata's
        # first source file (S2 256-scale labels look like this).
        if not src_file:
            md_sf = (row.get("metadata") or {}).get("source_files") or [""]
            src_file = str(md_sf[0])
        key = (src_file, ex_id, env)
        if key in seen_keys:
            continue
        prompt = prompt_index.get(key)
        if prompt is None:
            missing_prompt += 1
            continue
        seen_keys.add(key)
        f = _extract_features(prompt)
        feats.append(
            [
                f["prompt_length"],
                f["line_count"],
                f["digit_density"],
                f["token_count"],
            ]
        )
        oracle = str(row.get("oracle_budget", "b0")).lower()
        y.append(1 if oracle == "b1" else 0)
        ub = row.get("utility_by_budget", {}) or {}
        u_b0.append(float(ub.get("b0", 0.0) or 0.0))
        u_b1.append(float(ub.get("b1", 0.0) or 0.0))
        keep_records.append({"example_id": ex_id, "environment": env})

    if missing_prompt:
        print(
            f"[load] {label_path.name}: dropped {missing_prompt} rows without prompt match.",
            file=sys.stderr,
        )

    X = np.asarray(feats, dtype=float)
    y_arr = np.asarray(y, dtype=int)
    return X, y_arr, np.asarray(u_b0), np.asarray(u_b1), keep_records


# -----------------------------------------------------------------------------
# Source raw-file lists. These are the files referenced from the labels' metadata.
# -----------------------------------------------------------------------------
S1_RAW_FILES = [
    PROJECT_ROOT
    / "research"
    / "remote_runs"
    / "2026-03-24_pilot_s1_qwen25_7b_instruct_vote_l128"
    / "remote_pilot_s1_qwen25_7b_instruct_vote_l128.jsonl",
    PROJECT_ROOT
    / "research"
    / "remote_runs"
    / "2026-03-30_pilot_s1_qwen25_7b_instruct_vote_l256appendix"
    / "remote_pilot_s1_qwen25_7b_instruct_vote_off128_l256appendix.jsonl",
]
S2_RAW_FILES = [
    PROJECT_ROOT
    / "research"
    / "remote_runs"
    / "2026-03-25_pilot_s2_qwen25_7b_instruct_vote_l256"
    / "remote_pilot_s2_qwen25_7b_instruct_vote_l256.jsonl",
]
TARGET_RAW_FILES = {
    "T1": [
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-24_pilot_t1_qwen25_7b_instruct_vote_l128"
        / "remote_pilot_t1_qwen25_7b_instruct_vote_l128.jsonl",
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-30_pilot_t1_qwen25_7b_instruct_vote_l256appendix"
        / "remote_pilot_t1_qwen25_7b_instruct_vote_off128_l256appendix.jsonl",
    ],
    "T2": [
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-24_pilot_t2_qwen25_7b_instruct_vote_l128"
        / "remote_pilot_t2_qwen25_7b_instruct_vote_l128.jsonl",
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-30_pilot_t2_qwen25_7b_instruct_vote_l256appendix"
        / "remote_pilot_t2_qwen25_7b_instruct_vote_off128_l256appendix.jsonl",
    ],
    "T5": [
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-25_pilot_t5_qwen25_7b_instruct_vote_l128"
        / "remote_pilot_t5_qwen25_7b_instruct_vote_l128.jsonl",
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-30_pilot_t5_qwen25_7b_instruct_vote_l256appendix"
        / "remote_pilot_t5_qwen25_7b_instruct_vote_off128_l256appendix.jsonl",
    ],
    "T7": [
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-26_pilot_t7_mistral_7b_instruct_v03_vote_l128"
        / "remote_pilot_t7_mistral_7b_instruct_v03_vote_l128.jsonl",
        PROJECT_ROOT
        / "research"
        / "remote_runs"
        / "2026-03-30_pilot_t7_mistral_7b_instruct_v03_vote_l256appendix"
        / "remote_pilot_t7_mistral_7b_instruct_v03_vote_off128_l256appendix.jsonl",
    ],
}


# -----------------------------------------------------------------------------
# Cross-validation training of LR routers.
# -----------------------------------------------------------------------------
def _train_cv_logreg(
    X: np.ndarray, y: np.ndarray, *, seed: int = 13, n_splits: int = 5
) -> Dict[str, Any]:
    """5-fold CV with logistic regression. Returns mean train acc, mean predicted pi_b1
    on the source itself (averaged over fold validation predictions).

    If `y` has only one class (e.g., extreme imbalance after a fold split), we
    fall back to the constant prior.
    """
    n = len(X)
    if n == 0:
        return {"train_acc_mean": 0.0, "pi_b1_source_mean": 0.0, "fold_train_accs": []}

    classes = np.unique(y)
    if len(classes) < 2:
        # Edge case: one class only; the LR cannot fit.
        return {
            "train_acc_mean": 1.0,
            "pi_b1_source_mean": float(classes[0]),
            "fold_train_accs": [1.0] * n_splits,
        }

    kf = KFold(n_splits=n_splits, shuffle=True, random_state=seed)
    train_accs: List[float] = []
    val_pred_b1: List[float] = []
    val_acc: List[float] = []
    for fold_idx, (tr, va) in enumerate(kf.split(X)):
        X_tr, y_tr = X[tr], y[tr]
        X_va, y_va = X[va], y[va]
        if len(np.unique(y_tr)) < 2:
            # Fall back to majority class.
            maj = int(np.round(float(np.mean(y_tr))))
            preds_va = np.full(len(X_va), maj)
            train_acc = float(np.mean(y_tr == maj))
        else:
            clf = LogisticRegression(
                max_iter=2000, solver="lbfgs", random_state=seed
            )
            clf.fit(X_tr, y_tr)
            train_acc = float(clf.score(X_tr, y_tr))
            preds_va = clf.predict(X_va)
        train_accs.append(train_acc)
        val_pred_b1.extend([float(v) for v in preds_va])
        val_acc.append(float(np.mean(preds_va == y_va)))

    return {
        "train_acc_mean": float(np.mean(train_accs)),
        "fold_train_accs": [float(a) for a in train_accs],
        "fold_val_accs": [float(a) for a in val_acc],
        "pi_b1_source_mean": float(np.mean(val_pred_b1)),
    }


def _fit_full_lr(X: np.ndarray, y: np.ndarray, seed: int = 13) -> Any:
    """Fit a single LR on the full source data for transfer evaluation."""
    classes = np.unique(y)
    if len(classes) < 2:
        # Wrap a constant predictor so the rest of the pipeline keeps working.
        class _Const:
            def __init__(self, c: int) -> None:
                self.c = int(c)

            def predict(self, X: np.ndarray) -> np.ndarray:
                return np.full(len(X), self.c, dtype=int)

        return _Const(int(classes[0]))
    clf = LogisticRegression(max_iter=2000, solver="lbfgs", random_state=seed)
    clf.fit(X, y)
    return clf


# -----------------------------------------------------------------------------
# Main pipeline
# -----------------------------------------------------------------------------
def main() -> int:
    print("[phase-D] loading source datasets...")
    X_s1, y_s1, _, _, _ = _load_dataset(S1_LABELS, S1_RAW_FILES, expected_env="S1")
    X_s2, y_s2, _, _, _ = _load_dataset(S2_LABELS, S2_RAW_FILES, expected_env="S2")
    print(
        f"  S1: n={len(y_s1)}, b1-winner rate (q_S1) = {float(y_s1.mean()):.4f}"
    )
    print(
        f"  S2: n={len(y_s2)}, b1-winner rate (q_S2) = {float(y_s2.mean()):.4f}"
    )

    # Source configurations
    source_configs = {
        "S1_only": {"X": X_s1, "y": y_s1, "q_S": float(y_s1.mean())},
        "S2_only": {"X": X_s2, "y": y_s2, "q_S": float(y_s2.mean())},
        "S1_plus_S2": {
            "X": np.vstack([X_s1, X_s2]),
            "y": np.concatenate([y_s1, y_s2]),
            "q_S": float(np.concatenate([y_s1, y_s2]).mean()),
        },
    }

    cv_summary: Dict[str, Any] = {}
    fitted_models: Dict[str, Any] = {}
    for name, cfg in source_configs.items():
        cv = _train_cv_logreg(cfg["X"], cfg["y"], seed=13, n_splits=5)
        cv_summary[name] = {
            "n_train": int(len(cfg["y"])),
            "q_S": cfg["q_S"],
            **cv,
        }
        fitted_models[name] = _fit_full_lr(cfg["X"], cfg["y"], seed=13)
        print(
            f"[cv] {name}: n={len(cfg['y'])}, q_S={cfg['q_S']:.4f}, "
            f"train_acc={cv['train_acc_mean']:.4f}, "
            f"pi_b1_source={cv['pi_b1_source_mean']:.4f}"
        )

    # Load targets
    print("[phase-D] loading target datasets...")
    target_data: Dict[str, Dict[str, Any]] = {}
    for tname, tpath in TARGET_LABELS.items():
        Xt, yt, ub0, ub1, _ = _load_dataset(
            tpath, TARGET_RAW_FILES[tname], expected_env=tname
        )
        target_data[tname] = {
            "X": Xt,
            "y": yt,
            "u_b0": ub0,
            "u_b1": ub1,
        }
        print(
            f"  {tname}: n={len(yt)}, b1-winner rate={float(yt.mean()):.4f}, "
            f"u_b0_mean={ub0.mean():.4f}, u_b1_mean={ub1.mean():.4f}"
        )

    # Evaluate transfer
    csv_rows: List[Dict[str, Any]] = []
    pred_jsonl: List[Dict[str, Any]] = []
    for src_name, model in fitted_models.items():
        cv = cv_summary[src_name]
        for tname, td in target_data.items():
            preds = model.predict(td["X"])
            pi_b1 = float(np.mean(preds))
            # Per-example utility = u_b1 if predicted=1 else u_b0
            util_lr = float(
                np.mean(
                    np.where(preds == 1, td["u_b1"], td["u_b0"])
                )
            )
            util_pool2_b0 = float(np.mean(td["u_b0"]))
            util_pool2_b1 = float(np.mean(td["u_b1"]))
            gain_vs_b0 = util_lr - util_pool2_b0
            csv_rows.append(
                {
                    "source_config": src_name,
                    "q_S": cv["q_S"],
                    "n_train": cv["n_train"],
                    "train_acc": cv["train_acc_mean"],
                    "target": tname,
                    "pi_b1_predicted": pi_b1,
                    "utility_lr": util_lr,
                    "utility_pool2_b0": util_pool2_b0,
                    "utility_pool2_b1": util_pool2_b1,
                    "utility_gain_vs_pool2_b0": gain_vs_b0,
                }
            )
            pred_jsonl.append(
                {
                    "source_config": src_name,
                    "target": tname,
                    "n_target": int(len(td["y"])),
                    "pi_b1_predicted": pi_b1,
                    "predicted_b1_count": int(preds.sum()),
                    "utility_lr": util_lr,
                    "utility_pool2_b0": util_pool2_b0,
                    "utility_pool2_b1": util_pool2_b1,
                }
            )

    # Write CSV
    csv_path = OUT_DIR / "richer_policy_results.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        fieldnames = [
            "source_config",
            "q_S",
            "n_train",
            "train_acc",
            "target",
            "pi_b1_predicted",
            "utility_lr",
            "utility_pool2_b0",
            "utility_pool2_b1",
            "utility_gain_vs_pool2_b0",
        ]
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in csv_rows:
            row_out = dict(row)
            for k in ("q_S", "train_acc", "pi_b1_predicted", "utility_lr",
                      "utility_pool2_b0", "utility_pool2_b1",
                      "utility_gain_vs_pool2_b0"):
                row_out[k] = f"{row_out[k]:.6f}"
            writer.writerow(row_out)
    print(f"[phase-D] wrote CSV to {csv_path}")

    # Write CV summary
    cv_path = OUT_DIR / "richer_policy_cv_summary.json"
    cv_path.write_text(
        json.dumps(cv_summary, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"[phase-D] wrote CV summary to {cv_path}")

    # Write predictions
    pred_path = OUT_DIR / "richer_policy_predictions.jsonl"
    with pred_path.open("w", encoding="utf-8") as fh:
        for r in pred_jsonl:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[phase-D] wrote predictions to {pred_path}")

    # Concise stdout summary table
    print("\n[phase-D] === Summary Table ===")
    print(f"{'source_config':<14} {'target':<5} {'pi_b1':>7} {'u_lr':>7} {'u_b0':>7} {'gain':>7}")
    for r in csv_rows:
        print(
            f"{r['source_config']:<14} {r['target']:<5} "
            f"{r['pi_b1_predicted']:7.4f} {r['utility_lr']:7.4f} "
            f"{r['utility_pool2_b0']:7.4f} {r['utility_gain_vs_pool2_b0']:+7.4f}"
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
