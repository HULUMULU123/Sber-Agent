from __future__ import annotations

import pandas as pd


def _add_rolling_side(df: pd.DataFrame, side: str, amt_col: str, windows=(7, 14, 30, 90)) -> pd.DataFrame:
    """
    Строим ежедневный ряд по каждому ИНН и считаем роллинги.
    Возвращаем df, расширенный колонками:
    {side}_roll_sum_{W}d, {side}_roll_cnt_{W}d, {side}_roll_mean_{W}d, ...
    """
    inn_col = f"{side}_inn"
    parts = []

    need = df[[inn_col, "date", amt_col]].copy()
    need[amt_col] = need[amt_col].fillna(0.0)

    for inn, sub in need.groupby(inn_col):
        daily = sub.groupby("date")[amt_col].sum().to_frame("amt_day").sort_index()

        idx = pd.date_range(daily.index.min(), daily.index.max(), freq="D")
        daily = daily.reindex(idx, fill_value=0.0)
        daily["tx_day"] = (daily["amt_day"] > 0).astype(int)
        daily.index.name = "date"

        for W in windows:
            daily[f"{side}_roll_sum_{W}d"] = daily["amt_day"].rolling(W, min_periods=1).sum()
            daily[f"{side}_roll_cnt_{W}d"] = daily["tx_day"].rolling(W, min_periods=1).sum()
            daily[f"{side}_roll_mean_{W}d"] = daily["amt_day"].rolling(W, min_periods=1).mean()
            daily[f"{side}_roll_std_{W}d"] = daily["amt_day"].rolling(W, min_periods=1).std().fillna(0.0)
            daily[f"{side}_roll_p95_{W}d"] = daily["amt_day"].rolling(W, min_periods=1).quantile(0.95)

        daily = daily.reset_index()
        daily[inn_col] = inn
        parts.append(daily)

    rolls = pd.concat(parts, ignore_index=True)
    return df.merge(rolls, on=["date", inn_col], how="left")


def transform(df: pd.DataFrame, windows=(7, 14, 30, 90)) -> pd.DataFrame:
    """
    4) Роллинги по дебитору и кредитору.
    """
    df = df.copy()
    df = _add_rolling_side(df, "debit", "debit_amount", windows=windows)
    df = _add_rolling_side(df, "credit", "credit_amount", windows=windows)
    return df
