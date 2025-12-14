"""
Cleaning utilities for the Telecom Customer Churn dataset.

This project dataset contains some unrealistic / corrupted values (e.g., negative ages,
negative subscription length, huge complaint values). This module provides a transparent,
rule-based cleaning function that is easy to explain in the report.
"""
from __future__ import annotations

import pandas as pd
import numpy as np

def _to_numeric(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out.columns = [c.strip().replace("  ", " ").replace(" ", "_") for c in out.columns]
    for c in out.columns:
        out[c] = pd.to_numeric(out[c], errors="coerce")
    return out

def clean_churn_df(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Returns: (clean_df, report)
      - clean_df: cleaned dataframe
      - report: dict with before/after counts and rules applied
    """
    df = _to_numeric(raw_df)

    report = {"rows_before": int(df.shape[0]), "rules": []}

    # Basic: remove duplicated rows (rare but harmless)
    before = df.shape[0]
    df = df.drop_duplicates()
    report["rules"].append({"rule":"drop_duplicates", "removed": int(before - df.shape[0])})

    # Expected non-negative columns (domain constraints)
    nonneg_cols = [
        "Call_Failure","Charge_Amount","Seconds_of_Use","Frequency_of_use",
        "Frequency_of_SMS","Distinct_Called_Numbers","Customer_Value","FN","FP",
        "Subscription_Length","Age"
    ]
    for c in nonneg_cols:
        if c in df.columns:
            before = df.shape[0]
            df.loc[df[c] < 0, c] = np.nan
            report["rules"].append({"rule":f"set_negative_to_nan:{c}", "affected": int(before - df.dropna(subset=[c]).shape[0])})

    # Complains appears intended as binary; coerce: <=0 -> 0, >0 -> 1
    if "Complains" in df.columns:
        # Treat negative as missing, then binarize
        df.loc[df["Complains"] < 0, "Complains"] = np.nan
        df["Complains"] = (df["Complains"] > 0).astype("float")  # float to allow NaN earlier
        report["rules"].append({"rule":"binarize_Complains", "note":"values >0 mapped to 1, else 0"})

    # Tariff_Plan expected in {1,2}
    if "Tariff_Plan" in df.columns:
        before = df.shape[0]
        df.loc[~df["Tariff_Plan"].isin([1,2]), "Tariff_Plan"] = np.nan
        report["rules"].append({"rule":"Tariff_Plan_in_{1,2}_else_nan"})

    # Status expected in {1,2} (based on dataset)
    if "Status" in df.columns:
        df.loc[~df["Status"].isin([1,2]), "Status"] = np.nan
        report["rules"].append({"rule":"Status_in_{1,2}_else_nan"})

    # Age: realistic bound (0, 100]; values above likely corrupted (dataset shows 233)
    if "Age" in df.columns:
        df.loc[(df["Age"] <= 0) | (df["Age"] > 100), "Age"] = np.nan
        report["rules"].append({"rule":"Age_in_(0,100]_else_nan"})

    # Subscription length: realistic bound (0, 60]; dataset max ~47; keep buffer
    if "Subscription_Length" in df.columns:
        df.loc[(df["Subscription_Length"] <= 0) | (df["Subscription_Length"] > 60), "Subscription_Length"] = np.nan
        report["rules"].append({"rule":"Subscription_Length_in_(0,60]_else_nan"})

    # Remove rows missing core fields needed for analysis
    core = ["Churn","Subscription_Length","Age","Tariff_Plan","Customer_Value"]
    core = [c for c in core if c in df.columns]
    before = df.shape[0]
    df = df.dropna(subset=core)
    report["rules"].append({"rule":f"drop_rows_missing_core:{core}", "removed": int(before - df.shape[0])})

    # Ensure churn is 0/1
    if "Churn" in df.columns:
        df["Churn"] = df["Churn"].astype(int)

    report["rows_after"] = int(df.shape[0])
    report["rows_removed_total"] = int(report["rows_before"] - report["rows_after"])
    return df, report
