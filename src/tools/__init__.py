"""Tools for AI Agents - Functions that agents can call."""
from .calculator import calculator
from .loan_tools import fetch_loan_data

__all__ = [
    "calculator",
    "fetch_loan_data",
]
