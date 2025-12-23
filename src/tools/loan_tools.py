"""Loan data tools for fetching loan application data."""
import asyncio
import json


async def _fetch_loan_data_async(application_id: str) -> dict:
    """Internal async function to fetch loan data."""
    
    # Mock async operation - simulates database/API delay
    await asyncio.sleep(0.5)  # Simulate network latency
    
    # Mock loan database
    mock_loans = {
        "LOAN-2024-001": {
            "application_id": "LOAN-2024-001",
            "applicant_name": "Nelson Bighetti",
            "employer_name": "Lil Sebastian Team abc",
            "annual_income": 175000.00,
            "ssn_last_four": "1121",
            "date_of_birth": "1990-05-20",
            "current_address": "100 Larkin Street, San Francisco, CA 94102",
            "tax_year": 2024,
        },
        "LOAN-2024-002": {
            "application_id": "LOAN-2024-002",
            "applicant_name": "Jane Doe",
            "employer_name": "Tech Innovations Inc",
            "annual_income": 95000.00,
            "ssn_last_four": "5678",
            "date_of_birth": "1990-07-22",
            "current_address": "456 Oak Ave, Silicon Valley, CA 94000",
            "tax_year": 2024,
        },
    }
    
    if application_id in mock_loans:
        return mock_loans[application_id]
    
    raise ValueError(f"Loan application not found: {application_id}")


def fetch_loan_data(application_id: str) -> str:
    """Fetch loan data by application ID.
    
    This is the sync version used by ReAct agent as a tool.
    Internally runs async operation and waits for response.
    
    Args:
        application_id: The loan application ID (e.g., "LOAN-2024-001").
        
    Returns:
        JSON string with loan data.
        
    Example:
        fetch_loan_data("LOAN-2024-001") → '{"applicant_name": "John Smith", ...}'
    """
    try:
        loan_data = asyncio.run(_fetch_loan_data_async(application_id))
        return json.dumps(loan_data)
    except Exception as e:
        return json.dumps({
            "error": str(e),
            "application_id": application_id
        })
