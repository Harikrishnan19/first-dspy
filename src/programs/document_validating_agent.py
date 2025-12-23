"""Document Validation Agent - Validates loan documents using ReAct."""
import dspy

from tools import upload_document, fetch_loan_data, get_validation_rules
from signatures.document_validating import DocumentValidationSignature


class DocumentValidatingAgent(dspy.Module):
    """A ReAct agent that validates loan documents.
    
    This agent uses three tools:
    1. upload_document - Uploads document for LLM to see (dspy.Image)
    2. fetch_loan_data - Fetches loan application data to compare against
    3. get_validation_rules - Gets validation rules for the document type (uses LLM)
    
    The agent then validates:
    - Does the document type match the expected type?
    - Does the document data match the loan application data?
    
    Example:
        agent = DocumentValidatingAgent()
        result = agent.validate(
            application_id="LOAN-2024-001",
            document_path="docs/w2_form.pdf",
            expected_type="w2"
        )
        print(result)
        # {
        #     "is_valid": True,
        #     "invalid_reasons": []
        # }
    """
    
    def __init__(self, max_iters: int = 6):
        """Initialize the Document Validator Agent.
        
        Args:
            max_iters: Maximum number of reasoning/action steps.
                      Default 6 allows for: upload, fetch, get_rules, validate.
        """
        super().__init__()
        self.agent = dspy.ReAct(
            signature=DocumentValidationSignature,
            tools=[upload_document, fetch_loan_data, get_validation_rules],
            max_iters=max_iters,
        )
    
    def forward(
        self, 
        application_id: str, 
        document_path: str, 
        expected_type: str
    ) -> dspy.Prediction:
        """Validate a loan document.
        
        Args:
            application_id: The loan application ID.
            document_path: Path to the document file (PDF, PNG, JPG).
            expected_type: Expected document type (e.g., 'w2', 'drivers_license').
            
        Returns:
            Prediction with:
            - is_valid: "True" or "False"
            - invalid_reasons: Description of validation failures or "None"
        """
        return self.agent(
            application_id=application_id,
            document_path=document_path,
            expected_type=expected_type
        )
    
    def validate(
        self, 
        application_id: str, 
        document_path: str, 
        expected_type: str
    ) -> dict:
        """Convenience method that returns a clean dict.
        
        Args:
            application_id: The loan application ID.
            document_path: Path to the document file.
            expected_type: Expected document type.
            
        Returns:
            Dict with:
            - is_valid: bool
            - invalid_reasons: list of strings (empty if valid)
        """
        result = self(
            application_id=application_id,
            document_path=document_path,
            expected_type=expected_type
        )
        
        # Parse is_valid
        is_valid = str(result.is_valid).lower().strip() == "true"
        
        # Parse invalid_reasons
        invalid_reasons_raw = result.invalid_reasons
        if invalid_reasons_raw.lower().strip() in ["none", "[]", "", "n/a"]:
            invalid_reasons = []
        else:
            # Try to parse as list or keep as single string
            invalid_reasons = [invalid_reasons_raw] if invalid_reasons_raw else []
        
        return {
            "is_valid": is_valid,
            "invalid_reasons": invalid_reasons
        }

