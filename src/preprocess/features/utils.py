from __future__ import annotations

import hashlib
import re 

def norm_col(s:str) -> str:
    '''
    Нормализация имен колонок
    '''
    return str(s).strip().lower()

def make_txn_id(date, debit_inn, credit_inn, amount, purpose) -> str:
    '''
   Стабильный id операции на основе ключевых полей для удобства идентификации
    '''
    parts = [str(date), str(debit_inn), str(credit_inn), str(amount), str(purpose)]
    raw = '||'.join(parts)
    return hashlib.sha256(raw.encode('utf-8')).hexdigest()

def clean_text(s: str) -> str:
    '''
    Нормализация текста назначения платежа:
        - lower
        - только буквы, цифры и пробелы
    '''
    s = str(s).lower()
    s = re.sub(r'[^a-zа-я0-9\s]', ' ', s)
    return re.sub(r"\s+", " ", s).strip()