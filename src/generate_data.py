"""
generate_data.py — Build a realistic synthetic ITSM incident dataset.

Produces data/raw/incidents.csv (~6,000 incidents over 12 months) with the
kind of structure a ServiceNow / IT service-desk export would have, so the
whole analytics pipeline can run end-to-end without sourcing private data.

Patterns baked in (so the analysis finds something real):
  - P1 incidents are rare but breach SLA more often
  - Volume skews to business hours and weekdays
  - A seasonal spike (year-end / payroll periods)
  - Reopened tickets resolve slower
  - Some assignment groups underperform on SLA

USAGE:  python src/generate_data.py
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 6000

PRIORITIES = ["P1", "P2", "P3", "P4"]
PRIORITY_WEIGHTS = [0.04, 0.16, 0.50, 0.30]
SLA_TARGET_HOURS = {"P1": 4, "P2": 8, "P3": 24, "P4": 72}

CATEGORIES = [
    "Payroll System", "Access / Identity", "Network", "Hardware",
    "Software / Application", "Email", "Database", "Telephony",
]
CATEGORY_WEIGHTS = [0.18, 0.20, 0.10, 0.12, 0.22, 0.08, 0.06, 0.04]

ASSIGNMENT_GROUPS = [
    "Service Desk L1", "Payroll Support L2", "Infrastructure L2",
    "Applications L2", "Network Ops", "Identity & Access",
]
CHANNELS = ["Phone", "Email", "Self-Service Portal", "Chat"]
CHANNEL_WEIGHTS = [0.35, 0.25, 0.30, 0.10]
SITES = ["London", "Manchester", "Leeds", "Glasgow", "Remote"]


def make_open_times(n):
    """Opened timestamps over the last 12 months, business-hours/weekday skewed,
    with a seasonal year-end spike."""
    start = pd.Timestamp("2025-06-01")
    days = rng.integers(0, 365, size=n)
    # seasonal spike: extra weight to days 180-220 (year-end-ish)
    spike = rng.random(n) < 0.15
    days = np.where(spike, rng.integers(180, 221, size=n), days)

    base = start + pd.to_timedelta(days, unit="D")
    # business-hours skew: hours 8-18 most likely
    hours = rng.choice(range(24), size=n,
                       p=_hour_dist())
    minutes = rng.integers(0, 60, size=n)
    ts = base + pd.to_timedelta(hours, unit="h") + pd.to_timedelta(minutes, unit="m")

    # push most weekend tickets down (lower volume)
    is_weekend = ts.dayofweek >= 5
    keep = ~is_weekend | (rng.random(n) < 0.3)
    return ts, keep


def _hour_dist():
    w = np.ones(24) * 0.5
    for h in range(8, 19):
        w[h] = 4.0
    return w / w.sum()


def resolution_hours(priority, reopened, group):
    base = {"P1": 3.0, "P2": 6.5, "P3": 18.0, "P4": 50.0}[priority]
    val = rng.gamma(shape=2.0, scale=base / 2.0)
    if reopened:
        val *= rng.uniform(1.4, 2.2)
    # two groups run slow
    if group in ("Payroll Support L2", "Network Ops"):
        val *= rng.uniform(1.1, 1.5)
    return round(val, 2)


def main():
    opened, keep = make_open_times(N)
    df = pd.DataFrame({"opened_at": opened})[keep].reset_index(drop=True)
    n = len(df)

    df["incident_id"] = ["INC" + str(1000000 + i) for i in range(n)]
    df["priority"] = rng.choice(PRIORITIES, size=n, p=PRIORITY_WEIGHTS)
    df["category"] = rng.choice(CATEGORIES, size=n, p=CATEGORY_WEIGHTS)
    df["assignment_group"] = rng.choice(ASSIGNMENT_GROUPS, size=n)
    df["channel"] = rng.choice(CHANNELS, size=n, p=CHANNEL_WEIGHTS)
    df["site"] = rng.choice(SITES, size=n)
    df["reopened"] = rng.random(n) < 0.08

    df["resolution_time_hours"] = [
        resolution_hours(p, r, g)
        for p, r, g in zip(df["priority"], df["reopened"], df["assignment_group"])
    ]
    df["sla_target_hours"] = df["priority"].map(SLA_TARGET_HOURS)
    df["sla_breached"] = df["resolution_time_hours"] > df["sla_target_hours"]
    df["resolved_at"] = df["opened_at"] + pd.to_timedelta(
        df["resolution_time_hours"], unit="h"
    )

    cols = [
        "incident_id", "opened_at", "resolved_at", "priority", "category",
        "assignment_group", "channel", "site", "reopened",
        "sla_target_hours", "resolution_time_hours", "sla_breached",
    ]
    df = df[cols].sort_values("opened_at").reset_index(drop=True)
    df.to_csv("data/raw/incidents.csv", index=False)
    print(f"Wrote data/raw/incidents.csv  ({len(df):,} incidents)")
    print(f"Overall SLA breach rate: {df['sla_breached'].mean():.1%}")


if __name__ == "__main__":
    main()
