"""Loan data tools for fetching loan application data."""
import asyncio
import json

from data import LOAN_DATA


async def _fetch_loan_data_async(application_id: str) -> dict:
    """Internal async function to fetch loan data."""
    
    # Mock async operation - simulates database/API delay
    await asyncio.sleep(0.1)  # Simulate network latency
    
    # Find loan in LOAN_DATA
    for loan in LOAN_DATA:
        if loan.get("id") == application_id:
            return loan
    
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
    print(f"[DEBUG] fetch_loan_data: START - application_id={application_id}")
    try:
        loan_data = asyncio.run(_fetch_loan_data_async(application_id))
        print(f"[DEBUG] fetch_loan_data: SUCCESS - Found loan data for {application_id}")
        return json.dumps(loan_data)
    except Exception as e:
        print(f"[DEBUG] fetch_loan_data: ERROR - {type(e).__name__}: {e}")
        return json.dumps({
            "error": str(e),
            "application_id": application_id
        })
