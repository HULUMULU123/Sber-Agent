from __future__ import annotations

import pandas as pd

from .utils import make_txn_id

def transform(df: pd.DataFrame) -> pd.DataFrame:
    '''
    Базовая подготовка 
        - date -> datetime normalize 
        - debit_amount/credit_amount -> numeric
        - amount = debit_amount (если есть) иначе credit_amount
        - заполнение NaN нулями для сторон
        - txn_id
        - сортировка
    '''
    df = df.copy()

    df['date'] = pd.to_datetime(df['date'], errors='coerce').dt.normalize()

    for col in ['debit_amount', 'credit_amount']:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    df['amount'] = df['debit_amount'].fillna(df['credit_amount'])
    df['debit_amount'] = df['debit_amount'].fillna(0.0)
    df['credit_amount'] = df['credit_amount'].fillna(0.0)
    df['amount'] = df['amount'].fillna(0.0)

    if 'txn_id' not in df.columns:
        df["txn_id"] = df.apply(
            lambda r: make_txn_id(
                r.get("date", ""),
                r.get("debit_inn", ""),
                r.get("credit_inn", ""),
                r.get("amount", ""),
                r.get("purpose", ""),
            ),
            axis=1,
        )
    df = df.sort_values(['date', 'txn_id']).reset_index(drop=True)
    return df