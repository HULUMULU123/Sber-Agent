from __future__ import annotations

from dataclasses import dataclass
import pandas as pd

@dataclass(frozen=True)
class Schema:
    '''
    Данные для конкретного doc_type:
    required: колонки, без которых пайплайн не запускается
    optional: колонки, которые могут быть, но не являются обязательными
    '''
    required: set[str]
    optional: set[str] = frozenset()

FINAL_RISK_DATA_SCHEMA = Schema(
    required={
        'date',
        'debit_inn',
        'credit_inn',
        'debit_amount',
        'credit_amount',
        'purpose',
    },
    optional={
        'debit_account',
        'credit_account',
        'debit_name',
        'credit_name',
    },
)

SCHEMAS_BY_DOC_TYPE: dict[str, Schema] = {
    'excel_data_debit_and_credit_info': FINAL_RISK_DATA_SCHEMA
}

def validate_input_df(df: pd.DataFrame, schema: Schema) -> None:
    '''
    Проверка, чтобы не падать где то в середине создания фич
    '''
    missing = schema.required - set(df.columns)
    if missing:
        raise ValueError(f"Input DataFrame missing required columns: {sorted(missing)}")
