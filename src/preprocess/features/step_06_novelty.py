# src/preprocess/features/step_06_novelty.py
from __future__ import annotations

import pandas as pd


def _rolling_new_counterparty(gr: pd.DataFrame) -> pd.Series:
    """
    Для каждой строки внутри группы debit_inn:
    - 1 если кредитор встречается впервые в истории
    - 0 если уже встречался
    Потом берём rolling mean(30) => доля "новых" контрагентов в последние 30 операций (по индексу).
    """
    seen = set()
    flags = []
    for c in gr["credit_inn"]:
        flags.append(0 if c in seen else 1)
        seen.add(c)
    return pd.Series(flags, index=gr.index).rolling(30, min_periods=1).mean()


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    6) Новизна контрагентов по дебитору (скользящее окно 30 операций).
    """
    df = df.copy()

    df["debit_new_counterparty_30d"] = (
        df.sort_values(["debit_inn", "date", "txn_id"])
          .groupby("debit_inn", group_keys=False)
          .apply(_rolling_new_counterparty)
          .fillna(0.0)
    )
    return df
