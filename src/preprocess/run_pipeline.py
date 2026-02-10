# src/preprocess/run_pipeline.py
from __future__ import annotations

import asyncio
import pandas as pd

from reading import read_and_identify  # твой пакет reading
from preprocess.features.pipeline import build_features_by_type


async def run_pipeline(path: str) -> pd.DataFrame:
    """
    Асинхронная точка входа:
    1) reading: читаем файл + определяем doc_type
    2) preprocess: строим фичи для этого типа
    """
    read_result = await read_and_identify(path)

    doc_type = read_result.doc_type
    doc = read_result.document

    if doc.table is None:
        raise ValueError(f"Document {doc.path} has no table (cannot build features)")

    # Генерация фич CPU-bound: уводим в thread, чтобы не блокировать event loop
    features_df = await asyncio.to_thread(build_features_by_type, doc_type, doc.table)

    return features_df
