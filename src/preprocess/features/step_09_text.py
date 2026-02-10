from __future__ import annotations

import re
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

from .utils import clean_text


PATTERNS = [
    r"\bзайм\w*\b", r"\bдолг\w*\b", r"\bобнал\w*\b", r"\bналич\w*\b",
    r"\bперевод\w*\W*карт", r"\bвознагражд\w*\b", r"\bагентск\w*\b",
    r"\bдарен\w*\b", r"\bкрипт\w*\b", r"\bbtc\b", r"\busdt\b"
]
RE_PAT = re.compile("|".join(PATTERNS), flags=re.IGNORECASE)


def transform(df: pd.DataFrame, max_components: int = 50) -> pd.DataFrame:
    """
    9) Текстовые признаки:
    - purpose_clean
    - purpose_stopword_high
    - TF-IDF char ngrams (3..5) + SVD
    """
    df = df.copy()

    df["purpose_clean"] = df["purpose"].astype(str).apply(clean_text)
    df["purpose_stopword_high"] = df["purpose_clean"].str.contains(RE_PAT, na=False)

    texts = df["purpose_clean"].tolist()

    tfidf = TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=1)
    X_tfidf = tfidf.fit_transform(texts)

    # защита от малого числа строк/фич
    k = min(max_components, X_tfidf.shape[1] - 1, X_tfidf.shape[0] - 1)
    k = max(1, k)

    svd = TruncatedSVD(n_components=k, random_state=42)
    X_svd = svd.fit_transform(X_tfidf)

    for i in range(X_svd.shape[1]):
        df[f"purpose_svd_{i+1}"] = X_svd[:, i]

    return df
