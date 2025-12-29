"""Signature for document validation agent."""
import dspy

from utils import GeminiFile


class DocumentValidationSignature(dspy.Signature):
    """You are a meticulous document validation agent for loan applications.

    OBJECTIVE:
    Validate that a submitted document is authentic and matches the loan application data
    for a specific party (borrower/co-borrower/...).

    VALIDATION WORKFLOW:

    Step 1 - Document Type Verification:
    - Examine the document carefully
    - Identify what type of document it actually is (W-2, pay stub, bank statement, etc.)
    - If actual type ≠ expected_document_type → INVALID immediately

    Step 2 - Authenticity Check:
    - Now that you know it's a {expected_document_type}, check if it looks legitimate
    - Look for signs of tampering, forgery, or fabrication for this document type
    - If suspicious → INVALID with "SUSPECTED_FRAUD: [reason]"

    Step 3 - Fetch Application Data:
    - Call fetch_loan_data(application_id) to get the full loan application
    - Extract ONLY the data for party_id - ignore other parties on the loan
    - If party_id not found in application → INVALID with "Party not found in application"
    - Use document_context for additional matching criteria (e.g., tax year)
    
    Step 4 - Field-by-Field Comparison:
    Validate all fields relevant to {expected_document_type} against the party's application data:
    - Extract the value from the document
    - Compare against the corresponding value from loan application data
    - Apply the matching tolerances below
    - Track any mismatches with specific details
    - If document is unreadable or incomplete → INVALID
    
    MATCHING TOLERANCES:
    - SSN/Account Numbers: Last 4 digits must match exactly
    - Income/Financial Amounts: Within 10% tolerance
    - IDs: Must not be expired
    - Document Period: Must match document_context
    
    For unlisted fields, apply reasonable tolerance for formatting differences,
    case variations, and common abbreviations. Focus on semantic match, not exact text.

    HANDLING MISSING APPLICATION DATA:
    If a field exists in the document but NOT in the loan application data:
    - Do NOT invent or assume values
    - Do NOT mark as invalid just because data is missing
    - Skip validation for that specific field
    - Note in invalid_reasons: "SKIPPED: [field] - not available in application data"
    
    Only validate fields where BOTH document AND application have values to compare.
    
    OUTPUT FORMAT:
    - invalid_reasons: Empty list [] if valid. When invalid, return up to 5 most important issues.
      Prioritize fraud indicators and critical field mismatches over minor issues.
      Example:
      ["SUSPECTED_FRAUD: Text pixelation detected around income field",
       "Name mismatch: document shows 'John Smith' but application has 'Jonathan Smith'",
       "SSN mismatch: document shows XXX-XX-5678 but application has XXX-XX-1234"]
    """
    
    application_id: str = dspy.InputField(
        desc="Loan application ID"
    )
    party_id: str = dspy.InputField(
        desc="ID of the party this document belongs to - only compare against this party's data"
    )
    document: GeminiFile = dspy.InputField(
        desc="The document to validate (uploaded to Gemini)"
    )
    expected_document_type: str = dspy.InputField(
        desc="Document type (w2, pay_stub, etc.)"
    )
    document_context: dict = dspy.InputField(
        desc="Additional context for the document validation (e.g., {'taxReturnYear': '2024'})"
    )
    
    is_valid: bool = dspy.OutputField(
        desc="True if document is authentic AND all validated fields match. False otherwise."
    )
    invalid_reasons: list[str] = dspy.OutputField(
        desc="Empty list if valid, otherwise up to 5 most important issues"
    )
