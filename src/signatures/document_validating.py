"""Signature for document validation agent."""
import dspy


class DocumentValidationSignature(dspy.Signature):
    """Validate a loan document against loan application data.
    
    You are a document validation expert. Your task is to:
    1. Examine the uploaded document carefully
    2. Compare it against the loan application data
    3. Determine if the document is valid
    
    IMPORTANT extraction guidelines:
    - For SSN: Extract the COMPLETE number first (e.g., 999001111), then take the LAST 4 digits (1111)
    - For names: Compare the full name, ignore case differences
    - For income/wages: Allow up to 10% difference
    - For addresses: Compare street, city, state, zip - minor formatting differences are OK
    
    Be careful when reading numbers from documents - double-check digit extraction.
    """
    
    application_id: str = dspy.InputField(
        desc="The loan application ID to fetch data for"
    )
    document_path: str = dspy.InputField(
        desc="Path to the document file to validate"
    )
    expected_type: str = dspy.InputField(
        desc="Expected document type (e.g., 'w2', 'drivers_license', 'passport')"
    )
    
    is_valid: bool = dspy.OutputField(
        desc="True if document passes all critical validations, False otherwise"
    )
    invalid_reasons: str = dspy.OutputField(
        desc="List of validation failures. Use 'None' if document is valid. Be specific about mismatches."
    )

