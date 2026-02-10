from __future__ import annotations

import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    7) Транзитные признаки.
    Предполагает, что есть:
    - days_since_last_cr
    - daily_total_credit
    - daily_total_debit
    - credit_roll_sum_7d, debit_roll_sum_7d
    """
    df = df.copy()

    df["transit_flag_same_day"] = (
        (df["days_since_last_cr"] == 0) &
        (df["daily_total_credit"] > 0) &
        (df["daily_total_debit"] > 0)
    ).astype(int)

    df["net_flow_ratio_7d"] = (
        (df["credit_roll_sum_7d"] - df["debit_roll_sum_7d"]) /
        (df["credit_roll_sum_7d"] + df["debit_roll_sum_7d"] + 1e-6)
    ).clip(-1, 1)

    return df
