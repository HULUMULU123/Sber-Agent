from __future__ import annotations

from pathlib import Path

import pandas as pd

from .doc_types import DocFormat, ReadDocument, UnsupportedFormatError


def detect_format(path: Path) -> DocFormat:
    '''
    Определеяет входной формат документа (csv, pdf, xlsx)
    '''
    ext = path.suffix.lower().lstrip(".")
    if ext == "csv":
        return DocFormat.csv
    if ext in {"xlsx", "xlsm", "xltx", "xltm", 'xls'}:
        return DocFormat.xlsx
    if ext == "pdf":
        return DocFormat.pdf
    raise UnsupportedFormatError(f"Unsupported file extension: .{ext}")


def read_document(path: str) -> ReadDocument:
    '''
    Читает файл в указанных расширениях и подгоняет к указанному формату
    '''
    p = Path(path)
    fmt = detect_format(p)

    if fmt == DocFormat.csv:
        df = pd.read_csv(p)
        return ReadDocument(
            path=str(p),
            format=fmt,
            table=df,
            meta={"columns": list(df.columns), "rows": int(df.shape[0])},
        )

    if fmt == DocFormat.xlsx:
        df = pd.read_excel(p, sheet_name=0)
        return ReadDocument(
            path=str(p),
            format=fmt,
            table=df,
            meta={"columns": list(df.columns), "rows": int(df.shape[0]), "sheet": 0},
        )

    # if fmt == DocFormat.pdf:
    #     # Если хочешь таблицы из PDF — сюда подключаешь camelot (в отдельном env)
    #     import camelot  # camelot-py[cv]

    #     tables = camelot.read_pdf(str(p), pages="all", flavor="lattice")
    #     if tables.n == 0:
    #         raise UnsupportedFormatError(f"No tables detected in PDF: {p}")

    #     df = pd.concat([t.df for t in tables], ignore_index=True)
    #     return ReadDocument(
    #         path=str(p),
    #         format=fmt,
    #         table=df,
    #         meta={"tables_detected": tables.n, "rows": int(df.shape[0]), "cols": int(df.shape[1])},
    #     )

    raise UnsupportedFormatError(f"Unsupported format: {fmt}")
