"""Tools for AI Agents - Functions that agents can call."""
from .calculator import calculator
from .document_tools import upload_document
from .loan_tools import fetch_loan_data
from .validation_rules import get_validation_rules

__all__ = [
    "calculator",
    "upload_document",
    "fetch_loan_data",
    "get_validation_rules",
]
