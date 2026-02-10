# src/reading/models.py
from __future__ import annotations

from pydantic import BaseModel

from .doc_types import DocFormat, ReadDocument


class ReadResult(BaseModel):
    """
    Нужен для вычисления фич
    """
    doc_type: str
    document: ReadDocument

    class Config:
        arbitrary_types_allowed = True
