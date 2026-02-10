from __future__ import annotations

import numpy as np
import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    5) Всплески и ускорения на основе роллингов.
    Предполагает, что step_04_rollings уже выполнен.
    """
    df = df.copy()

    df["debit_amount_spike_7d"] = df["debit_roll_sum_7d"] / (df["debit_roll_sum_30d"] / 4 + 1e-6)
    df["credit_amount_spike_7d"] = df["credit_roll_sum_7d"] / (df["credit_roll_sum_30d"] / 4 + 1e-6)

    df["debit_tx_spike_7d"] = df["debit_roll_cnt_7d"] / (df["debit_roll_cnt_30d"] / 4 + 1e-6)
    df["credit_tx_spike_7d"] = df["credit_roll_cnt_7d"] / (df["credit_roll_cnt_30d"] / 4 + 1e-6)

    df["debit_accel"] = (
        (df["debit_roll_sum_7d"] - df["debit_roll_sum_14d"]) /
        (df["debit_roll_sum_14d"] + 1e-6)
    ).clip(-10, 10)

    df["credit_accel"] = (
        (df["credit_roll_sum_7d"] - df["credit_roll_sum_14d"]) /
        (df["credit_roll_sum_14d"] + 1e-6)
    ).clip(-10, 10)

    df["debit_to_p95_90"] = df["debit_roll_sum_7d"] / (df["debit_roll_p95_90d"] + 1e-6)
    df["credit_to_p95_90"] = df["credit_roll_sum_7d"] / (df["credit_roll_p95_90d"] + 1e-6)

    return df
