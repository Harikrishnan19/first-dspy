"""Loan data tools for fetching loan application data."""
import asyncio
import json

from data import LOAN_DATA


async def _fetch_loan_data_async(application_id: str) -> dict:
    """Internal async function to fetch loan data."""
    
    # Mock async operation - simulates database/API delay
    await asyncio.sleep(0.1)  # Simulate network latency
    
    # LOAN_DATA is a single dict, check if ID matches
    if LOAN_DATA.get("id") == application_id:
        return LOAN_DATA
    
    raise ValueError(f"Loan application not found: {application_id}")


def fetch_loan_data(application_id: str) -> str:
    """Fetch loan data by application ID.
    
    This is the sync version used by ReAct agent as a tool.
    Internally runs async operation and waits for response.
    
    Args:
        application_id: The loan application ID (e.g., "c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d").
        
    Returns:
        JSON string with loan data including parties, income, employment, and documents.
        
    Example:
        fetch_loan_data("c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d") → '{"id": "...", "parties": [...], ...}'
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
