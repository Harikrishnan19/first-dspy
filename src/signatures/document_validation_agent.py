"""Signature for document validation agent."""
import dspy

from tools import GeminiFile


class DocumentValidationSignature(dspy.Signature):
    """You are a document validation agent for loan applications.
    
    Your job is to:
    1. Verify the document matches the expected type
    2. Compare document data against loan application data
    
    Steps:
    1. Look at the document and identify what type it is
    2. If it doesn't match expected_type, mark as invalid
    3. Call get_validation_rules(expected_type) to know what fields to check
    4. Call fetch_loan_data(application_id) to get loan details
    5. Compare each field from the document against loan data
    6. Return result
    
    Matching rules:
    - Names: ignore case differences
    - SSN last 4 digits: must match exactly
    - Income/wages: allow up to 10% difference
    - Addresses: allow minor formatting differences
    
    Output:
    - is_valid: True only if document type matches AND all fields match
    - invalid_reasons: "None" if valid, otherwise list each mismatch
    """
    
    document: GeminiFile = dspy.InputField(
        desc="The document to validate (uploaded to Gemini)"
    )
    expected_type: str = dspy.InputField(
        desc="Expected document type (w2, pay_stub, drivers_license, etc.)"
    )
    application_id: str = dspy.InputField(
        desc="Loan application ID"
    )
    
    is_valid: bool = dspy.OutputField(
        desc="True if valid, False if any mismatch"
    )
    invalid_reasons: str = dspy.OutputField(
        desc="'None' if valid, otherwise list mismatches"
    )
