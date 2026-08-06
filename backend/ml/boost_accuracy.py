"""
Try accuracy-boost configurations and report before/after metrics.

Configurations:
  1) baseline absolute target
  2) + market features (always on after rebuild)
  3) vs-SPY target
  4) magnitude filter |2d ret| >= threshold
  5) vs-SPY + magnitude
  6) confidence-gated selective prediction on the best config

Usage (from backend/):
    python -m ml.boost_accuracy
    python -m ml.boost_accuracy --min-move 0.01 --apply-best
"""

from __future__ import annotations

from pathlib import Path
import argparse
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, roc_auc_score

from ml.train_model import (
    FEATURES_PATH,
    META_PATH,
    MODEL_PATH,
    MODEL_COPY_PATH,
    METRICS_PATH,
    MIN_TRAIN_DATE,
    MAX_TRAIN_DATE,
    WALK_FORWARD_LOOKBACK_YEARS,
    make_model,
)
from ml.confidence_sweep import (
    DEFAULT_BANDS,
    selective_metrics,
    choose_operating_point,
    plot_curve,
)
from services.market_context_service import MARKET_FEATURE_COLUMNS

REPORT_PATH = Path(__file__).resolve().parent / "boost_accuracy_report.txt"

LEAK_COLS = {
    "Date",
    "Ticker",
    "Target",
    "Target_abs",
    "Target_vs_spy",
    "Forward_2d_Close",
    "Forward_2d_Return",
    "SPY_Forward_2d_Return",
    "Tomorrow_Close",
    "Tomorrow_Return",
}


def prepare_frame(
    raw: pd.DataFrame,
    *,
    target_mode: str,
    min_move: float,
) -> pd.DataFrame:
    df = raw.copy()
    df["Date"] = pd.to_datetime(df["Date"]).dt.normalize()
    df = df[(df["Date"] >= MIN_TRAIN_DATE) & (df["Date"] <= MAX_TRAIN_DATE)].copy()

    if "Forward_2d_Return" not in df.columns:
        raise RuntimeError("features.csv missing Forward_2d_Return; rebuild features.")

    if target_mode == "vs_spy":
        if "Target_vs_spy" not in df.columns:
            raise RuntimeError("features.csv missing Target_vs_spy; rebuild features.")
        df["Target"] = df["Target_vs_spy"].astype(int)
    else:
        if "Target_abs" in df.columns:
            df["Target"] = df["Target_abs"].astype(int)
        else:
            df["Target"] = (df["Forward_2d_Return"] > 0).astype(int)

    if min_move > 0:
        df = df[df["Forward_2d_Return"].abs() >= min_move].copy()

    df = df.dropna(subset=["Target"]).reset_index(drop=True)
    return df


def feature_matrix(df: pd.DataFrame):
    X = df.drop(columns=[c for c in LEAK_COLS if c in df.columns])
    # Drop any leftover object columns.
    X = X.select_dtypes(include=[np.number])
    y = df["Target"].astype(int)
    return X, y


def walk_forward(df: pd.DataFrame):
    X_all, y_all = feature_matrix(df)
    years = sorted(df["Date"].dt.year.unique())
    test_years = [y for y in years if y >= years[0] + 5]
    fold_rows = []
    all_true, all_pred, all_prob = [], [], []

    for year in test_years:
        train_mask = (
            (df["Date"].dt.year < year)
            & (df["Date"].dt.year >= year - WALK_FORWARD_LOOKBACK_YEARS)
        )
        test_mask = df["Date"].dt.year == year
        if train_mask.sum() < 300 or test_mask.sum() < 30:
            continue
        model = make_model()
        model.fit(X_all.loc[train_mask], y_all.loc[train_mask])
        prob = model.predict_proba(X_all.loc[test_mask])[:, 1]
        pred = (prob > 0.5).astype(int)
        y_test = y_all.loc[test_mask]
        fold_rows.append((year, int(test_mask.sum()), float(accuracy_score(y_test, pred))))
        all_true.append(y_test.to_numpy())
        all_pred.append(pred)
        all_prob.append(prob)

    if not fold_rows:
        raise RuntimeError("No walk-forward folds.")
    y_true = np.concatenate(all_true)
    y_pred = np.concatenate(all_pred)
    y_prob = np.concatenate(all_prob)
    return {
        "n": int(len(y_true)),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "auc": float(roc_auc_score(y_true, y_prob)),
        "folds": fold_rows,
        "y_true": y_true,
        "y_pred": y_pred,
        "y_prob": y_prob,
        "feature_columns": list(X_all.columns),
    }


def evaluate_config(raw: pd.DataFrame, name: str, target_mode: str, min_move: float):
    df = prepare_frame(raw, target_mode=target_mode, min_move=min_move)
    if len(df) < 400:
        return {
            "name": name,
            "target_mode": target_mode,
            "min_move": min_move,
            "n": len(df),
            "accuracy": float("nan"),
            "auc": float("nan"),
            "error": "too few rows",
        }
    result = walk_forward(df)
    # Selective metrics at a few bands
    selective = [
        selective_metrics(result["y_true"], result["y_prob"], band)
        for band in [0.0, 0.05, 0.10, 0.15, 0.18, 0.20]
    ]
    best_sel = choose_operating_point(
        pd.DataFrame(selective),
        target_acc=0.70,
        min_coverage=0.02,
    )
    return {
        "name": name,
        "target_mode": target_mode,
        "min_move": min_move,
        "n": result["n"],
        "accuracy": result["accuracy"],
        "auc": result["auc"],
        "selective": selective,
        "best_selective": best_sel,
        "folds": result["folds"],
        "y_true": result["y_true"],
        "y_prob": result["y_prob"],
        "feature_columns": result["feature_columns"],
        "df": df,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-move", type=float, default=0.01)
    parser.add_argument(
        "--apply-best",
        action="store_true",
        help="Retrain final model on the best config and update meta/report",
    )
    args = parser.parse_args()

    if not FEATURES_PATH.exists():
        raise FileNotFoundError(FEATURES_PATH)

    raw = pd.read_csv(FEATURES_PATH)
    has_market = all(c in raw.columns for c in ["SPY_Return_1d", "VIX_Close", "Rel_Return_1d"])
    has_vs_spy = "Target_vs_spy" in raw.columns
    print(f"Market features present: {has_market}")
    print(f"vs-SPY target present: {has_vs_spy}")

    configs = [
        ("abs_all_moves", "abs", 0.0),
        ("abs_mag_filter", "abs", args.min_move),
    ]
    if has_vs_spy:
        configs.extend(
            [
                ("vs_spy_all_moves", "vs_spy", 0.0),
                ("vs_spy_mag_filter", "vs_spy", args.min_move),
            ]
        )

    results = []
    for name, mode, move in configs:
        print(f"\n=== Evaluating {name} (mode={mode}, min_move={move}) ===")
        out = evaluate_config(raw, name, mode, move)
        results.append(out)
        if out.get("error"):
            print("  ERROR:", out["error"])
        else:
            print(
                f"  n={out['n']:,}  walk-forward acc={out['accuracy']:.4f}  "
                f"auc={out['auc']:.4f}"
            )
            if out.get("best_selective"):
                b = out["best_selective"]
                print(
                    f"  best selective: band={b['band']:.2f} "
                    f"cov={b['coverage']:.1%} acc={b['accuracy_on_calls']:.2%} "
                    f"meets70={b.get('meets_target')}"
                )

    ranked = sorted(
        [r for r in results if not r.get("error")],
        key=lambda r: (r["accuracy"], r["auc"]),
        reverse=True,
    )
    best = ranked[0] if ranked else None

    lines = [
        "SignalForge accuracy boost comparison",
        f"Market features in matrix: {has_market}",
        f"Magnitude threshold tested: {args.min_move:.2%}",
        "",
        f"{'config':<22} {'n':>7} {'acc':>8} {'auc':>8} {'sel_acc':>8} {'sel_cov':>8}",
        "-" * 70,
    ]
    for r in results:
        if r.get("error"):
            lines.append(f"{r['name']:<22} ERROR {r['error']}")
            continue
        b = r.get("best_selective") or {}
        sel_acc = b.get("accuracy_on_calls", float("nan"))
        sel_cov = b.get("coverage", float("nan"))
        lines.append(
            f"{r['name']:<22} {r['n']:7d} {r['accuracy']:8.4f} {r['auc']:8.4f} "
            f"{sel_acc:8.4f} {sel_cov:8.1%}"
        )

    lines.append("")
    if best:
        lines.append(
            f"BEST always-call config: {best['name']} "
            f"acc={best['accuracy']:.4f} auc={best['auc']:.4f}"
        )
        b = best.get("best_selective")
        if b:
            lines.append(
                f"Its best selective point: band={b['band']:.2f} "
                f"acc={b['accuracy_on_calls']:.2%} coverage={b['coverage']:.1%} "
                f"meets_70%={b.get('meets_target')}"
            )

    # Also find the global best selective accuracy across configs
    sel_candidates = []
    for r in results:
        for s in r.get("selective") or []:
            if s["n_called"] >= 50 and s["accuracy_on_calls"] == s["accuracy_on_calls"]:
                sel_candidates.append({**s, "config": r["name"]})
    if sel_candidates:
        top_sel = max(sel_candidates, key=lambda x: x["accuracy_on_calls"])
        lines.append(
            f"Best selective anywhere: {top_sel['config']} "
            f"band={top_sel['band']:.2f} acc={top_sel['accuracy_on_calls']:.2%} "
            f"coverage={top_sel['coverage']:.1%} n={top_sel['n_called']}"
        )

    text = "\n".join(lines)
    print("\n" + text)
    REPORT_PATH.write_text(text + "\n")
    print(f"\nSaved {REPORT_PATH}")

    if args.apply_best and best is not None:
        print(f"\nApplying best config: {best['name']}")
        df = best["df"]
        X, y = feature_matrix(df)
        model = make_model()
        model.fit(X, y)
        joblib.dump(model, MODEL_PATH)
        MODEL_COPY_PATH.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, MODEL_COPY_PATH)

        curve = pd.DataFrame(
            [
                selective_metrics(best["y_true"], best["y_prob"], band)
                for band in DEFAULT_BANDS
            ]
        )
        chosen = choose_operating_point(curve, target_acc=0.70, min_coverage=0.05)
        band = float(chosen["band"]) if chosen else 0.05
        # Prefer a moderate band for live UX if 70% unreachable.
        if chosen and not chosen.get("meets_target"):
            # Keep some live calls: use 0.08 if available in curve.
            band = 0.08

        meta = {
            "horizon": "48h",
            "min_train_date": MIN_TRAIN_DATE,
            "max_train_date": MAX_TRAIN_DATE,
            "flat_confidence_band": band,
            "validation": f"yearly_walk_forward_{WALK_FORWARD_LOOKBACK_YEARS}y",
            "target_mode": best["target_mode"],
            "min_move": best["min_move"],
            "walk_forward_accuracy": best["accuracy"],
            "walk_forward_auc": best["auc"],
            "feature_columns": best["feature_columns"],
            "boost_config": best["name"],
            "market_features": [c for c in MARKET_FEATURE_COLUMNS if c in X.columns],
        }
        if chosen:
            meta["selective_prediction_best_effort"] = {
                "band": float(chosen["band"]),
                "coverage": float(chosen["coverage"]),
                "accuracy_on_calls": float(chosen["accuracy_on_calls"]),
                "meets_target": bool(chosen.get("meets_target", False)),
            }
        META_PATH.write_text(json.dumps(meta, indent=2))

        METRICS_PATH.write_text(
            text
            + "\n\nApplied model: "
            + best["name"]
            + f"\nWalk-forward accuracy: {best['accuracy']:.4f}"
            + f"\nFlat band for live UI: {band:.2f}\n"
        )
        try:
            plot_curve(curve, chosen)
        except Exception as exc:
            print(f"Plot skipped: {exc}")
        print(f"Model saved → {MODEL_PATH}")
        print(f"Meta updated → {META_PATH}")


if __name__ == "__main__":
    main()
