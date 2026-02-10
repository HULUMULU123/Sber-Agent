from __future__ import annotations

from enum import Enum
from typing import Any, Optional

import pandas as pd
from pydantic import BaseModel, Field


class DocumentError(Exception):
    """Базовая ошибка пайплайна документов."""
    pass


class UnsupportedFormatError(DocumentError):
    pass


class UnknownDocumentTypeError(DocumentError):
    """Ни один шаблон не подошёл."""
    pass


class AmbiguousDocumentTypeError(DocumentError):
    """Подошло больше одного шаблона — невозможно однозначно определить тип."""
    pass


class DocFormat(str, Enum):
    csv = "csv"
    xlsx = "xlsx"
    pdf = "pdf"


class ReadDocument(BaseModel):
    """
    Результат чтения файла.
    Для csv/xlsx/pdf(табличный) заполняем table.
    """
    path: str
    format: DocFormat
    table: Optional[pd.DataFrame] = None
    meta: dict[str, Any] = Field(default_factory=dict)

    class Config:
        arbitrary_types_allowed = True
