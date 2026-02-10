from .doc_types import DocFormat
from .matcher import DocumentTemplate

TEMPLATE_A = DocumentTemplate(
    doc_type='excel_data_debit_and_credit_info',
    allowed_formats={DocFormat.csv, DocFormat.xlsx},
    required_columns={
        'date': {'dt', 'datetime', 'дата'},
        "debit_account": {"debit_acc"},
        "credit_account": {"credit_acc"},
        "debit_amount": {"amount_debit"},
        "credit_amount": {"amount_credit"},
        "purpose": {"назначение"},
    },
)

ALL_TEMPLATES = [TEMPLATE_A, ]