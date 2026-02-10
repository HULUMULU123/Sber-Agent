from __future__ import annotations

import numpy as np
import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    2) Суточные агрегаты:
    - суммы по дебитору/кредитору на дату
    - количество транзакций в день
    - доля транзакции от суточного оборота
    """
    df = df.copy()

    df["daily_total_debit"] = df.groupby(["debit_inn", "date"])["amount"].transform("sum")
    df["daily_total_credit"] = df.groupby(["credit_inn", "date"])["amount"].transform("sum")

    df["daily_debit_txn_count"] = df.groupby(["debit_inn", "date"])["amount"].transform(lambda s: (s > 0).sum())
    df["daily_credit_txn_count"] = df.groupby(["credit_inn", "date"])["amount"].transform(lambda s: (s > 0).sum())

    df["daily_debit_percent"] = (df["amount"] / df["daily_total_debit"].replace(0, np.nan)).fillna(0.0)
    df["daily_credit_percent"] = (df["amount"] / df["daily_total_credit"].replace(0, np.nan)).fillna(0.0)

    return df