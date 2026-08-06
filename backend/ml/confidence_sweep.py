"""
Sweep confidence bands for selective Up/Down predictions.

Walk-forward probabilities are reused across bands. For each band b, days with
|P(up)-0.5| < b are labeled Flat (abstain). Accuracy is measured only on
directional calls; coverage is the share of days that get a call.

Usage (from backend/):
    python -m ml.confidence_sweep
    python -m ml.confidence_sweep --target-acc 0.70 --min-coverage 0.05
"""

from __future__ import annotations

from pathlib import Path
import argparse
import json

import numpy as np
import pandas as pd

from ml.train_model import (
    FEATURES_PATH,
    META_PATH,
    MIN_TRAIN_DATE,
    MAX_TRAIN_DATE,
    ensure_targets,
    walk_forward_scores,
)

BACKEND_ROOT = Path(__file__).resolve().parent.parent
REPORT_PATH = Path(__file__).resolve().parent / "confidence_sweep_report.txt"
CURVE_CSV_PATH = (
    BACKEND_ROOT / "data" / "processed" / "confidence_accuracy_curve.csv"
)
PLOT_PATH = Path(__file__).resolve().parent / "confidence_accuracy_curve.png"

DEFAULT_BANDS = [
    0.00,
    0.02,
    0.05,
    0.08,
    0.10,
    0.12,
    0.15,
    0.18,
    0.20,
    0.22,
    0.25,
    0.30,
    0.35,
    0.40,
]


def selective_metrics(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    band: float,
) -> dict:
    edge = np.abs(y_prob - 0.5)
    called = edge >= band
    n_total = int(len(y_true))
    n_called = int(called.sum())
    coverage = n_called / n_total if n_total else 0.0

    if n_called == 0:
        return {
            "band": band,
            "n_total": n_total,
            "n_called": 0,
            "n_flat": n_total,
            "coverage": 0.0,
            "accuracy_on_calls": float("nan"),
            "flat_rate": 1.0,
            "up_call_rate": float("nan"),
            "mean_edge_on_calls": float("nan"),
        }

    y_call = y_true[called]
    p_call = y_prob[called]
    pred = (p_call > 0.5).astype(int)
    accuracy = float((pred == y_call).mean())
    return {
        "band": band,
        "n_total": n_total,
        "n_called": n_called,
        "n_flat": n_total - n_called,
        "coverage": coverage,
        "accuracy_on_calls": accuracy,
        "flat_rate": 1.0 - coverage,
        "up_call_rate": float((pred == 1).mean()),
        "mean_edge_on_calls": float(edge[called].mean()),
    }


def choose_operating_point(
    curve: pd.DataFrame,
    target_acc: float,
    min_coverage: float,
) -> dict | None:
    eligible = curve[
        (curve["accuracy_on_calls"] >= target_acc)
        & (curve["coverage"] >= min_coverage)
        & curve["accuracy_on_calls"].notna()
    ].copy()
    if eligible.empty:
        # Fall back: highest accuracy with enough coverage.
        eligible = curve[
            (curve["coverage"] >= min_coverage)
            & curve["accuracy_on_calls"].notna()
        ].copy()
        if eligible.empty:
            return None
        eligible = eligible.sort_values(
            ["accuracy_on_calls", "coverage"],
            ascending=[False, False],
        )
        row = eligible.iloc[0].to_dict()
        row["meets_target"] = bool(row["accuracy_on_calls"] >= target_acc)
        return row

    # Prefer the widest coverage that still clears the accuracy target.
    eligible = eligible.sort_values(
        ["coverage", "accuracy_on_calls"],
        ascending=[False, False],
    )
    row = eligible.iloc[0].to_dict()
    row["meets_target"] = True
    return row


def plot_curve(curve: pd.DataFrame, chosen: dict | None) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not available; skipping plot.")
        return

    fig, ax = plt.subplots(figsize=(8, 5))
    valid = curve.dropna(subset=["accuracy_on_calls"])
    ax.plot(
        valid["coverage"] * 100,
        valid["accuracy_on_calls"] * 100,
        marker="o",
        linewidth=2,
        label="Accuracy on calls",
    )
    ax.axhline(50, color="gray", linestyle="--", linewidth=1, label="Coin-flip")
    ax.axhline(70, color="green", linestyle=":", linewidth=1.5, label="70% target")
    if chosen is not None and pd.notna(chosen.get("accuracy_on_calls")):
        ax.scatter(
            [chosen["coverage"] * 100],
            [chosen["accuracy_on_calls"] * 100],
            s=120,
            zorder=5,
            color="crimson",
            label=f"Chosen band={chosen['band']:.2f}",
        )
    for _, row in valid.iterrows():
        ax.annotate(
            f"{row['band']:.2f}",
            (row["coverage"] * 100, row["accuracy_on_calls"] * 100),
            textcoords="offset points",
            xytext=(4, 4),
            fontsize=8,
        )
    ax.set_xlabel("Coverage (% of days with Up/Down call)")
    ax.set_ylabel("Accuracy on directional calls (%)")
    ax.set_title("Selective prediction: accuracy vs coverage")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="best")
    fig.tight_layout()
    fig.savefig(PLOT_PATH, dpi=140)
    plt.close(fig)
    print(f"Saved plot → {PLOT_PATH}")


def update_meta(band: float, chosen: dict, target_acc: float) -> None:
    meta = {}
    if META_PATH.exists():
        try:
            meta = json.loads(META_PATH.read_text())
        except json.JSONDecodeError:
            meta = {}
    meta["flat_confidence_band"] = float(band)
    meta["selective_prediction"] = {
        "target_accuracy": target_acc,
        "band": float(band),
        "coverage": float(chosen["coverage"]),
        "accuracy_on_calls": float(chosen["accuracy_on_calls"]),
        "n_called": int(chosen["n_called"]),
        "meets_target": bool(chosen.get("meets_target", False)),
    }
    META_PATH.write_text(json.dumps(meta, indent=2))
    print(f"Updated {META_PATH} flat_confidence_band={band:.2f}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target-acc", type=float, default=0.70)
    parser.add_argument("--min-coverage", type=float, default=0.05)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write the chosen band into model_meta.json for live Flat gating",
    )
    parser.add_argument(
        "--no-plot",
        action="store_true",
        help="Skip matplotlib curve plot",
    )
    args = parser.parse_args()

    if not FEATURES_PATH.exists():
        raise FileNotFoundError(f"Missing {FEATURES_PATH}")

    raw = pd.read_csv(FEATURES_PATH)
    raw["Date"] = pd.to_datetime(raw["Date"]).dt.normalize()
    raw = raw[
        (raw["Date"] >= MIN_TRAIN_DATE) & (raw["Date"] <= MAX_TRAIN_DATE)
    ].copy()
    df = ensure_targets(raw)
    df = df[
        (df["Date"] >= MIN_TRAIN_DATE) & (df["Date"] <= MAX_TRAIN_DATE)
    ].reset_index(drop=True)

    print("Running walk-forward to collect out-of-sample probabilities...")
    fold_rows, overall, y_true, _y_pred, y_prob = walk_forward_scores(df)
    print(
        f"Pooled walk-forward (always call): "
        f"acc={overall:.4f}, n={len(y_true):,}"
    )

    rows = [selective_metrics(y_true, y_prob, band) for band in DEFAULT_BANDS]
    curve = pd.DataFrame(rows)
    CURVE_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    curve.to_csv(CURVE_CSV_PATH, index=False)

    chosen = choose_operating_point(
        curve,
        target_acc=args.target_acc,
        min_coverage=args.min_coverage,
    )

    lines = [
        "SignalForge confidence sweep — selective Up/Down calls",
        "Metric: accuracy only on days where |P(up)-0.5| >= band",
        "Flat/abstain when |P(up)-0.5| < band",
        f"Walk-forward always-call accuracy: {overall:.4f}",
        f"Target accuracy: {args.target_acc:.0%}",
        f"Min coverage: {args.min_coverage:.0%}",
        "",
        f"{'band':>6}  {'coverage':>9}  {'acc_calls':>10}  "
        f"{'n_called':>8}  {'flat%':>7}  {'mean_edge':>10}",
        "-" * 62,
    ]
    for row in rows:
        acc = row["accuracy_on_calls"]
        acc_s = f"{acc:.4f}" if acc == acc else "   n/a"
        edge = row["mean_edge_on_calls"]
        edge_s = f"{edge:.4f}" if edge == edge else "   n/a"
        lines.append(
            f"{row['band']:6.2f}  {row['coverage']:8.1%}  {acc_s:>10}  "
            f"{row['n_called']:8d}  {row['flat_rate']:6.1%}  {edge_s:>10}"
        )

    lines.append("")
    if chosen is None:
        lines.append("No operating point found.")
    else:
        status = (
            "MEETS TARGET"
            if chosen.get("meets_target")
            else "BEST EFFORT (below target)"
        )
        lines.extend(
            [
                f"Chosen operating point ({status}):",
                f"  band = {chosen['band']:.2f}",
                f"  coverage = {chosen['coverage']:.1%} "
                f"({int(chosen['n_called']):,} / {int(chosen['n_total']):,} days)",
                f"  accuracy on calls = {chosen['accuracy_on_calls']:.2%}",
                f"  flat/abstain rate = {chosen['flat_rate']:.1%}",
            ]
        )
        if not chosen.get("meets_target"):
            lines.append(
                "  Note: could not reach target accuracy at the requested "
                "min coverage with current model edge."
            )

    lines.append("")
    lines.append("Yearly always-call fold accuracies:")
    lines.extend(
        f"  {year}: n={n}, acc={acc:.4f}" for year, n, acc in fold_rows
    )

    text = "\n".join(lines)
    print("\n" + text)
    REPORT_PATH.write_text(text + "\n")
    print(f"\nSaved report → {REPORT_PATH}")
    print(f"Saved curve CSV → {CURVE_CSV_PATH}")

    if not args.no_plot:
        plot_curve(curve, chosen)

    if args.apply and chosen is not None:
        if chosen.get("meets_target"):
            update_meta(float(chosen["band"]), chosen, args.target_acc)
        else:
            print(
                "Skipping --apply: chosen point does not meet the accuracy "
                "target. Live flat band left unchanged."
            )
            # Still record the sweep recommendation without changing inference.
            meta = {}
            if META_PATH.exists():
                try:
                    meta = json.loads(META_PATH.read_text())
                except json.JSONDecodeError:
                    meta = {}
            meta["selective_prediction_best_effort"] = {
                "target_accuracy": args.target_acc,
                "band": float(chosen["band"]),
                "coverage": float(chosen["coverage"]),
                "accuracy_on_calls": float(chosen["accuracy_on_calls"]),
                "n_called": int(chosen["n_called"]),
                "meets_target": False,
            }
            META_PATH.write_text(json.dumps(meta, indent=2))
            print(f"Recorded best-effort selective metrics in {META_PATH}")



if __name__ == "__main__":
    main()
