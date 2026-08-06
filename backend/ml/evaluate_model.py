"""Evaluate with yearly walk-forward over the configured training window."""

from pathlib import Path
import json

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
)
from xgboost import XGBClassifier

from ml.train_model import ensure_targets, feature_matrix

BACKEND_ROOT = Path(__file__).resolve().parent.parent
FEATURES_PATH = BACKEND_ROOT / "data" / "processed" / "features.csv"
META_PATH = Path(__file__).resolve().parent / "model_meta.json"
REPORT_PATH = Path(__file__).resolve().parent / "evaluation_report.txt"
LOOKBACK_YEARS = 8


def main():
    meta = json.loads(META_PATH.read_text()) if META_PATH.exists() else {}
    min_date = meta.get("min_train_date", "2010-09-12")
    max_date = meta.get("max_train_date", "2026-07-20")
    band = float(meta.get("flat_confidence_band", 0.05))

    raw = pd.read_csv(FEATURES_PATH)
    raw["Date"] = pd.to_datetime(raw["Date"]).dt.normalize()
    raw = raw[(raw["Date"] >= min_date) & (raw["Date"] <= max_date)].copy()
    df = ensure_targets(raw)

    X_all, y_all = feature_matrix(df)
    years = sorted(df["Date"].dt.year.unique())
    test_years = [y for y in years if y >= years[0] + 5]

    fold_rows = []
    all_true, all_pred, all_prob = [], [], []
    for year in test_years:
        train_mask = (
            (df["Date"].dt.year < year)
            & (df["Date"].dt.year >= year - LOOKBACK_YEARS)
        )
        test_mask = df["Date"].dt.year == year
        if train_mask.sum() < 300 or test_mask.sum() < 30:
            continue
        model = XGBClassifier(
            n_estimators=200,
            learning_rate=0.05,
            max_depth=2,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            eval_metric="logloss",
        )
        model.fit(X_all.loc[train_mask], y_all.loc[train_mask])
        prob = model.predict_proba(X_all.loc[test_mask])[:, 1]
        pred = (prob > 0.5).astype(int)
        y_test = y_all.loc[test_mask]
        acc = accuracy_score(y_test, pred)
        fold_rows.append((year, int(test_mask.sum()), float(acc)))
        all_true.append(y_test.to_numpy())
        all_pred.append(pred)
        all_prob.append(prob)

    y_true = np.concatenate(all_true)
    y_pred = np.concatenate(all_pred)
    y_prob = np.concatenate(all_prob)
    overall = accuracy_score(y_true, y_pred)
    auc = roc_auc_score(y_true, y_prob)
    majority = max(float((y_true == 0).mean()), float((y_true == 1).mean()))

    lines = [
        "SignalForge evaluation — multi-ticker walk-forward",
        f"Window: {min_date} → {max_date}",
        f"Rows: {len(df):,}",
        f"Flat band: {band}",
        f"Walk-forward accuracy: {overall:.4f}",
        f"ROC AUC: {auc:.4f}",
        f"Majority baseline: {majority:.4f}",
        f"Beats coin-flip: {overall > 0.5}",
        "",
        "Folds:",
        *[f"  {y}: n={n}, acc={a:.4f}" for y, n, a in fold_rows],
        "",
        classification_report(
            y_true, y_pred, target_names=["Down", "Up"], digits=4
        ),
        "Confusion matrix:",
        str(confusion_matrix(y_true, y_pred)),
    ]
    text = "\n".join(lines)
    print(text)
    REPORT_PATH.write_text(text + "\n")


if __name__ == "__main__":
    main()
