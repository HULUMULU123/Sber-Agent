# src/preprocess/features/step_03_intervals.py
from __future__ import annotations

import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Интервалы между операциями (по ИНН):
    - days_since_last_db: по дебитору
    - days_since_last_cr: по кредитору
    """
    df = df.copy()

    df["days_since_last_db"] = df.groupby("debit_inn")["date"].diff().dt.days.fillna(9999)
    df["days_since_last_cr"] = df.groupby("credit_inn")["date"].diff().dt.days.fillna(9999)

    return df
