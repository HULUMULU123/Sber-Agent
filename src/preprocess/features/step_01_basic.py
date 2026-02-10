from __future__ import annotations

import numpy as np 
import pandas as pd

def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Базовые признаки транзакции:
    - календарные
    - округления
    - длина/состав текста purpose
    """
    df = df.copy()

    df["day_of_week"] = df["date"].dt.dayofweek
    df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
    df["is_month_end"] = df["date"].dt.is_month_end.astype(int)
    df["month"] = df["date"].dt.month
    df["weekofyear"] = df["date"].dt.isocalendar().week.astype(int)

    df["log_amount"] = np.log1p(df["amount"].clip(lower=1))
    df["is_round_10k"] = (df["amount"] % 10000 == 0).astype(int)
    df["is_round_100k"] = (df["amount"] % 100000 == 0).astype(int)
    df["is_round_large"] = ((df["is_round_10k"] == 1) | (df["is_round_100k"] == 1)).astype(int)

    df["purpose_len"] = df["purpose"].astype(str).str.len()
    df["purpose_digits_ratio"] = df["purpose"].astype(str).str.count(r"\d") / (df["purpose_len"] + 1e-6)
    df["purpose_upper_ratio"] = df["purpose"].astype(str).str.count(r"[A-ZА-Я]") / (df["purpose_len"] + 1e-6)

    return df
