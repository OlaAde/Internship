"""
Train a 48-hour directional classifier on 2010-09-12 → 2026-07-20.

Validation: yearly walk-forward using up to 8 years of prior in-window
history. Final model is fit on all labeled rows in the requested window.
"""

from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
)
from xgboost import XGBClassifier

BACKEND_ROOT = Path(__file__).resolve().parent.parent
FEATURES_PATH = BACKEND_ROOT / "data" / "processed" / "features.csv"
MODEL_PATH = BACKEND_ROOT / "xgboost_model.pkl"
MODEL_COPY_PATH = BACKEND_ROOT / "ml" / "model" / "xgboost_model.pkl"
METRICS_PATH = BACKEND_ROOT / "ml" / "evaluation_report.txt"
META_PATH = BACKEND_ROOT / "ml" / "model_meta.json"

FLAT_CONFIDENCE_BAND = 0.05
MIN_TRAIN_DATE = "2010-09-12"
MAX_TRAIN_DATE = "2026-07-20"
WALK_FORWARD_LOOKBACK_YEARS = 8


def _label_forward_targets(group: pd.DataFrame) -> pd.DataFrame:
    out = group.sort_values("Date").drop_duplicates("Date").copy()
    out["Forward_2d_Close"] = out["Close"].shift(-2)
    out["Forward_2d_Return"] = (
        out["Forward_2d_Close"] - out["Close"]
    ) / out["Close"]
    out["Target"] = np.where(
        out["Forward_2d_Return"].isna(),
        np.nan,
        (out["Forward_2d_Return"] > 0).astype(float),
    )
    out = out.dropna(subset=["Target", "Forward_2d_Return"]).copy()
    out["Target"] = out["Target"].astype(int)
    return out


def ensure_targets(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["Date"] = pd.to_datetime(out["Date"]).dt.normalize()
    if "Ticker" in out.columns:
        parts = [
            _label_forward_targets(group)
            for _, group in out.groupby("Ticker", sort=False)
        ]
        out = pd.concat(parts, ignore_index=True)
    else:
        out = _label_forward_targets(out)
    out = out.drop(
        columns=["Tomorrow_Close", "Tomorrow_Return"],
        errors="ignore",
    )
    return out.reset_index(drop=True)


def feature_matrix(df: pd.DataFrame):
    drop_cols = {
        "Date",
        "Ticker",
        "Target",
        "Forward_2d_Close",
        "Forward_2d_Return",
        "Tomorrow_Close",
        "Tomorrow_Return",
    }
    X = df.drop(columns=[c for c in drop_cols if c in df.columns])
    y = df["Target"]
    return X, y


def make_model():
    return XGBClassifier(
        n_estimators=200,
        learning_rate=0.05,
        max_depth=2,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        eval_metric="logloss",
    )


def walk_forward_scores(df: pd.DataFrame):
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
        acc = accuracy_score(y_test, pred)
        fold_rows.append((year, int(test_mask.sum()), float(acc)))
        all_true.append(y_test.to_numpy())
        all_pred.append(pred)
        all_prob.append(prob)

    if not fold_rows:
        raise RuntimeError("Walk-forward produced no folds.")

    y_true = np.concatenate(all_true)
    y_pred = np.concatenate(all_pred)
    y_prob = np.concatenate(all_prob)
    overall = accuracy_score(y_true, y_pred)
    return fold_rows, overall, y_true, y_pred, y_prob


def main():
    if not FEATURES_PATH.exists():
        raise FileNotFoundError(
            f"Missing {FEATURES_PATH}. Run prepare_data first."
        )

    raw = pd.read_csv(FEATURES_PATH)
    raw["Date"] = pd.to_datetime(raw["Date"]).dt.normalize()
    raw = raw[
        (raw["Date"] >= MIN_TRAIN_DATE) & (raw["Date"] <= MAX_TRAIN_DATE)
    ].copy()
    raw.to_csv(FEATURES_PATH, index=False)

    df = ensure_targets(raw)
    df = df[
        (df["Date"] >= MIN_TRAIN_DATE) & (df["Date"] <= MAX_TRAIN_DATE)
    ].reset_index(drop=True)
    if len(df) < 400:
        raise RuntimeError("Not enough rows in the requested training window.")

    print("Training dataset shape:", df.shape)
    print("Date range:", df["Date"].min().date(), "→", df["Date"].max().date())
    if "Ticker" in df.columns:
        print("Tickers:", ", ".join(sorted(df["Ticker"].unique())))
        nonzero = int((df.get("article_count", 0) > 0).sum())
        print(
            f"Non-zero sentiment rows: {nonzero:,} "
            f"({100 * nonzero / max(len(df), 1):.1f}%)"
        )
    print("\nTarget distribution (1=Up, 0=Down):")
    print(df["Target"].value_counts())

    fold_rows, overall, y_true, y_pred, y_prob = walk_forward_scores(df)
    auc = roc_auc_score(y_true, y_prob)
    majority = max(float((y_true == 0).mean()), float((y_true == 1).mean()))

    X, y = feature_matrix(df)
    final_model = make_model()
    final_model.fit(X, y)

    report = classification_report(
        y_true, y_pred, target_names=["Down", "Up"], digits=4
    )
    matrix = confusion_matrix(y_true, y_pred)
    fold_lines = [
        f"  {year}: n={n}, acc={acc:.4f}" for year, n, acc in fold_rows
    ]

    lines = [
        "SignalForge evaluation — 48h directional classifier",
        "Training target: Up vs Down over next 2 trading sessions",
        f"Training window: {MIN_TRAIN_DATE} → {MAX_TRAIN_DATE}",
        f"Actual labeled rows: {df['Date'].min().date()} → {df['Date'].max().date()}",
        f"Validation: yearly walk-forward with {WALK_FORWARD_LOOKBACK_YEARS}y lookback",
        f"Inference Flat band: |P(up)-0.5| < {FLAT_CONFIDENCE_BAND}",
        f"Walk-forward overall accuracy: {overall:.4f}",
        f"ROC AUC: {auc:.4f}",
        f"Coin-flip baseline: 0.5000",
        f"Majority baseline (pooled test): {majority:.4f}",
        f"Beats coin-flip (>50%): {overall > 0.5}",
        "",
        "Fold accuracies:",
        *fold_lines,
        "",
        "Classification report (pooled walk-forward):",
        report,
        "Confusion matrix [Down, Up]:",
        str(matrix),
    ]
    text = "\n".join(lines)
    print("\n" + text)

    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.write_text(text + "\n")
    META_PATH.write_text(
        json.dumps(
            {
                "horizon": "48h",
                "min_train_date": MIN_TRAIN_DATE,
                "max_train_date": MAX_TRAIN_DATE,
                "flat_confidence_band": FLAT_CONFIDENCE_BAND,
                "validation": f"yearly_walk_forward_{WALK_FORWARD_LOOKBACK_YEARS}y",
                "feature_columns": list(X.columns),
            },
            indent=2,
        )
    )

    joblib.dump(final_model, MODEL_PATH)
    MODEL_COPY_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(final_model, MODEL_COPY_PATH)
    print(f"\nModel saved to {MODEL_PATH}")

    if overall <= 0.5:
        raise SystemExit(
            "Model failed PRD validity check (walk-forward accuracy ≤ 50%)."
        )


if __name__ == "__main__":
    main()
