"""Document Validation Agent - Validates loan documents using Gemini."""
import dspy

from config import init, Provider
from tools import fetch_loan_data
from utils import upload_file_for_gemini
from signatures import DocumentValidationSignature


class DocumentValidationAgent(dspy.Module):
    """A ReAct agent that validates loan documents using Gemini.
    
    This agent is Gemini-specific and configures its own LLM.
    
    Flow:
    1. Upload document to Gemini File API
    2. Verify document type matches expected_document_type
    3. Check document authenticity (fraud detection)
    4. Fetch loan application data for the specified party
    5. Compare document fields against application data
    6. Return validation result with any issues found
    
    Example:
        agent = DocumentValidationAgent()
        result = agent.validate(
            application_id="c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
            party_id="party-nelson-001",
            document_path="docs/w2_form.pdf",
            expected_document_type="w2",
            document_context={"taxReturnYear": "2024"}
        )
    """
    
    def __init__(self, max_iters: int = 6):
        """Initialize the Document Validation Agent.
        
        Configures DSPy with Gemini automatically.
        
        Args:
            max_iters: Maximum number of reasoning/action steps.
        """
        super().__init__()
        
        # Configure DSPy with Gemini
        init(Provider.GEMINI)
        
        self.agent = dspy.ReAct(
            signature=DocumentValidationSignature,
            tools=[fetch_loan_data],
            max_iters=max_iters,
        )
        print(f"[DEBUG] DocumentValidationAgent: ReAct agent initialized (max_iters={max_iters})")
    
    def forward(
        self, 
        application_id: str,
        party_id: str,
        document_path: str, 
        expected_document_type: str,
        document_context: dict | None = None
    ) -> dspy.Prediction:
        """Validate a loan document.
        
        Args:
            application_id: The loan application ID.
            party_id: The party ID this document belongs to.
            document_path: Path to the document file.
            expected_document_type: Expected document type (e.g., 'w2', 'drivers_license').
            document_context: Extra context for validation (e.g., {'taxReturnYear': '2024'}).
            
        Returns:
            Prediction with is_valid and invalid_reasons.
        """
        document_context = document_context or {}
        
        print(f"[DEBUG] === Starting validation ===")
        print(f"[DEBUG] Application: {application_id}")
        print(f"[DEBUG] Party: {party_id}")
        print(f"[DEBUG] Document: {document_path}")
        print(f"[DEBUG] Expected type: {expected_document_type}")
        print(f"[DEBUG] Context: {document_context}")
        
        # Upload document to Gemini
        print(f"[DEBUG] Uploading to Gemini: {document_path}")
        document = upload_file_for_gemini(document_path)
        
        # Run ReAct agent
        print(f"[DEBUG] Running ReAct agent...")
        result = self.agent(
            document=document,
            expected_document_type=expected_document_type,
            application_id=application_id,
            party_id=party_id,
            document_context=document_context,
        )
        
        print(f"[DEBUG] Result: is_valid={result.is_valid}")
        print(f"[DEBUG] Result: invalid_reasons={result.invalid_reasons}")
        
        return result
    
    def validate(
        self, 
        application_id: str,
        party_id: str,
        document_path: str, 
        expected_document_type: str,
        document_context: dict | None = None
    ) -> dict:
        """Validate a document and return a clean dict result.
        
        Args:
            application_id: The loan application ID.
            party_id: The party ID this document belongs to.
            document_path: Path to the document file.
            expected_document_type: Expected document type.
            document_context: Extra context for validation.
            
        Returns:
            Dict with:
            - is_valid: bool
            - invalid_reasons: list of strings (empty if valid)
        """
        result = self(
            application_id=application_id,
            party_id=party_id,
            document_path=document_path,
            expected_document_type=expected_document_type,
            document_context=document_context
        )
        
        # Parse is_valid
        is_valid = str(result.is_valid).lower().strip() == "true"
        
        return {
            "is_valid": is_valid,
            "invalid_reasons": result.invalid_reasons or []
        }
