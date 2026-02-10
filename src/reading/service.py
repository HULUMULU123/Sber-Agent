from __future__ import annotations

import asyncio
from pathlib import Path

from reading.models import ReadResult
from reading.reader import read_document
from reading.templates import ALL_TEMPLATES
from reading.matcher import identify_document


def _read_and_identify_sync(path: str) -> ReadResult:
    """
    Синхронная логика: читаем файл → определяем тип → возвращаем объект.
    """
    doc = read_document(path)
    doc_type = identify_document(doc, ALL_TEMPLATES)
    return ReadResult(doc_type=doc_type, document=doc)


async def read_and_identify(path: str) -> ReadResult:
    """
    Асинхронная обёртка.
    Чтение файла и pandas — блокирующие, поэтому уводим в thread.
    """
    return await asyncio.to_thread(_read_and_identify_sync, path)
