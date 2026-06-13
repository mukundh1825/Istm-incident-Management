"""
analysis.py — EDA + SLA-breach prediction for ITSM incidents.

Runs the descriptive analytics (KPIs, breakdowns, trend) and trains a
classifier that flags incidents at risk of breaching SLA — the "so what
do we do about it" layer that lifts this from reporting to decision support.

USAGE:  python src/analysis.py
Outputs: console KPIs + data/processed/*.csv summaries + figures/*.png
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, roc_auc_score

os.makedirs("data/processed", exist_ok=True)
os.makedirs("figures", exist_ok=True)


def load():
    df = pd.read_csv("data/raw/incidents.csv", parse_dates=["opened_at", "resolved_at"])
    df["month"] = df["opened_at"].dt.to_period("M").astype(str)
    df["hour"] = df["opened_at"].dt.hour
    df["weekday"] = df["opened_at"].dt.day_name()
    return df


def kpis(df):
    print("=== HEADLINE KPIs ===")
    print(f"Total incidents      : {len(df):,}")
    print(f"MTTR (hours)         : {df['resolution_time_hours'].mean():.2f}")
    print(f"SLA breach rate      : {df['sla_breached'].mean():.1%}")
    print(f"Reopen rate          : {df['reopened'].mean():.1%}\n")

    by_priority = df.groupby("priority").agg(
        volume=("incident_id", "count"),
        mttr=("resolution_time_hours", "mean"),
        breach_rate=("sla_breached", "mean"),
    ).round(3)
    by_priority.to_csv("data/processed/by_priority.csv")
    print(by_priority, "\n")

    by_group = df.groupby("assignment_group")["sla_breached"].mean().sort_values(ascending=False)
    by_group.round(3).to_csv("data/processed/breach_by_group.csv")
    print("Breach rate by assignment group:\n", by_group.round(3), "\n")


def plots(df):
    # Monthly trend
    monthly = df.groupby("month").agg(
        volume=("incident_id", "count"),
        breach_rate=("sla_breached", "mean"),
    )
    fig, ax1 = plt.subplots(figsize=(9, 4))
    ax1.bar(monthly.index, monthly["volume"], alpha=0.4, label="Volume")
    ax2 = ax1.twinx()
    ax2.plot(monthly.index, monthly["breach_rate"], color="crimson", marker="o", label="Breach rate")
    ax1.set_xticklabels(monthly.index, rotation=45, ha="right")
    ax1.set_ylabel("Volume"); ax2.set_ylabel("SLA breach rate")
    ax1.set_title("Monthly incident volume & SLA breach rate")
    plt.tight_layout(); plt.savefig("figures/monthly_trend.png", dpi=120); plt.close()
    print("Saved figures/monthly_trend.png")


def model(df):
    """Predict SLA breach. Note: resolution_time_hours is excluded — it is only
    known AFTER resolution, so using it would be target leakage."""
    print("=== SLA-BREACH PREDICTION ===")
    features_cat = ["priority", "category", "assignment_group", "channel", "site", "weekday"]
    features_num = ["hour", "sla_target_hours"]
    X = df[features_cat + features_num]
    X = X.assign(reopened=df["reopened"].astype(int))
    y = df["sla_breached"].astype(int)

    pre = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), features_cat),
    ], remainder="passthrough")

    clf = Pipeline([("pre", pre), ("lr", LogisticRegression(max_iter=1000))])
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    clf.fit(Xtr, ytr)
    pred = clf.predict(Xte)
    proba = clf.predict_proba(Xte)[:, 1]

    print(classification_report(yte, pred, digits=3))
    print(f"ROC-AUC: {roc_auc_score(yte, proba):.3f}")


def main():
    df = load()
    kpis(df)
    plots(df)
    model(df)


if __name__ == "__main__":
    main()
