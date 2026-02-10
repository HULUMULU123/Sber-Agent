# src/preprocess/features/pipeline.py
from __future__ import annotations

import pandas as pd

from .schema import SCHEMAS_BY_DOC_TYPE, validate_input_df
from . import step_00_prepare
from . import step_01_basic
from . import step_02_daily
from . import step_03_intervals
from . import step_04_rollings
from . import step_05_spikes
from . import step_06_novelty
from . import step_07_transit
from . import step_08_profiles
from . import step_09_text


def build_features_final_risk_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Пайплайн фич конкретно для excel_data_debit_and_credit_info.
    """
    schema = SCHEMAS_BY_DOC_TYPE["excel_data_debit_and_credit_info"]
    validate_input_df(df, schema)

    print("features: step_00_prepare")
    df = step_00_prepare.transform(df)
    print("features: step_01_basic")
    df = step_01_basic.transform(df)
    print("features: step_02_daily")
    df = step_02_daily.transform(df)
    print("features: step_03_intervals")
    df = step_03_intervals.transform(df)
    print("features: step_04_rollings")
    df = step_04_rollings.transform(df, windows=(7, 14, 30, 90))
    print("features: step_05_spikes")
    df = step_05_spikes.transform(df)
    print("features: step_06_novelty")
    df = step_06_novelty.transform(df)
    print("features: step_07_transit")
    df = step_07_transit.transform(df)
    print("features: step_08_profiles")
    df = step_08_profiles.transform(df)
    print("features: step_09_text")
    df = step_09_text.transform(df, max_components=50)
    return df


def build_features_by_type(doc_type: str, df: pd.DataFrame) -> pd.DataFrame:
    """
    Роутер по типу документа.
    Когда добавишь 2 новых типа — просто добавишь сюда 2 функции.
    """
    if doc_type == "excel_data_debit_and_credit_info":
        return build_features_final_risk_data(df)

    raise ValueError(f"No feature pipeline configured for doc_type={doc_type!r}")
