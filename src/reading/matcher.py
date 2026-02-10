from __future__ import annotations

from typing import Sequence

import pandas as pd
from pydantic import BaseModel, Field

from .doc_types import (
    AmbiguousDocumentTypeError,
    DocFormat,
    ReadDocument,
    UnknownDocumentTypeError,
)


def norm(s: str) -> str:
    """Нормализуем имена колонок: trim + lower."""
    return str(s).strip().lower()


class DocumentTemplate(BaseModel):
    """
    Минимальный шаблон:
    - допустимые форматы
    - обязательные колонки (с учётом алиасов)
    """
    doc_type: str
    allowed_formats: set[DocFormat]

    
    required_columns: dict[str, set[str]] = Field(default_factory=dict)

    def validate(self, doc: ReadDocument) -> tuple[bool, list[str]]:
        """
        Возвращает:
        - ok: прошёл ли документ шаблон
        - errors: список причин, если не прошёл
        """
        errors: list[str] = []

        # 1) формат
        if doc.format not in self.allowed_formats:
            errors.append(f"format {doc.format} not in {sorted(self.allowed_formats)}")
            return False, errors

        # 2) таблица должна существовать (потому что колонки проверяем)
        if doc.table is None:
            errors.append("document has no table to validate columns")
            return False, errors

        cols = {norm(c) for c in doc.table.columns}

        # 3) обязательные колонки
        missing: list[str] = []
        for canonical, aliases in self.required_columns.items():
            names = {norm(canonical)} | {norm(a) for a in aliases}
            if not (cols & names):
                missing.append(canonical)

        if missing:
            errors.append(f"missing required columns: {missing}")
            return False, errors

        return True, []


def identify_document(doc: ReadDocument, templates: Sequence[DocumentTemplate]) -> str:
    """
    Возвращает doc_type, если ровно один шаблон подошёл.
    Если ни один — UnknownDocumentTypeError.
    Если больше одного — AmbiguousDocumentTypeError.
    """
    matched: list[str] = []
    diagnostics: list[str] = []

    for t in templates:
        ok, errs = t.validate(doc)
        if ok:
            matched.append(t.doc_type)
        else:
            diagnostics.append(f"- {t.doc_type}: " + "; ".join(errs))

    if len(matched) == 1:
        return matched[0]

    if len(matched) == 0:
        raise UnknownDocumentTypeError(
            "No templates matched.\nDiagnostics:\n" + "\n".join(diagnostics)
        )

    raise AmbiguousDocumentTypeError(
        f"Multiple templates matched: {matched}. "
        f"Make templates stricter (more columns / keywords / other checks)."
    )
