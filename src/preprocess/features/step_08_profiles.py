from __future__ import annotations

import pandas as pd


def _build_entity_profile(df: pd.DataFrame, inn_col: str, amt_col: str) -> pd.DataFrame:
    """
    Глобальный профиль по ИНН:
    - total/mean/std/median по сумме
    - число уникальных партнёров
    - txn_count (положительных)
    - active_days
    """
    partner_col = "credit_inn" if inn_col == "debit_inn" else "debit_inn"

    prof = df.groupby(inn_col).agg(
        total_amount=(amt_col, "sum"),
        mean_amount=(amt_col, "mean"),
        std_amount=(amt_col, "std"),
        median_amount=(amt_col, "median"),
        unique_partners=(partner_col, "nunique"),
        txn_count=(amt_col, lambda s: (s > 0).sum()),
        active_days=("date", "nunique"),
    ).fillna(0.0)

    prof.columns = [f"{inn_col}_{c}" for c in prof.columns]
    return prof.reset_index()


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    8) Entity profile для debit_inn и credit_inn.
    """
    df = df.copy()

    prof_debit = _build_entity_profile(df, "debit_inn", "debit_amount")
    prof_credit = _build_entity_profile(df, "credit_inn", "credit_amount")

    df = df.merge(prof_debit, on="debit_inn", how="left")
    df = df.merge(prof_credit, on="credit_inn", how="left")

    return df
