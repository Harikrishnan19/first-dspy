"""Document Validation Agent - Validates loan documents using Gemini."""
import dspy
from pathlib import Path

from config import init, Provider
from tools import fetch_loan_data, get_validation_rules, GeminiFile, upload_document_to_gemini
from signatures import DocumentValidationSignature


class DocumentValidationAgent(dspy.Module):
    """A ReAct agent that validates loan documents using Gemini.
    
    This agent is Gemini-specific and configures its own LLM.
    
    Flow:
    1. Upload document to Gemini File API (stored on Google's servers)
    2. Pass file URI to Gemini - it reads the document using its own resources
    3. Fetch loan application data and validation rules
    4. Compare document content against loan data
    5. Return validation result
    
    Example:
        agent = DocumentValidationAgent()
        result = agent.validate(
            application_id="LOAN-2024-001",
            document_path="docs/w2_form.pdf",
            expected_type="w2"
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
            tools=[fetch_loan_data, get_validation_rules],
            max_iters=max_iters,
        )
        print(f"[DEBUG] DocumentValidationAgent: ReAct agent initialized (max_iters={max_iters})")
    
    def _upload_document(self, document_path: str) -> GeminiFile:
        """Upload document to Gemini File API.
        
        Args:
            document_path: Path to the document file (PDF, PNG, JPG, etc.)
            
        Returns:
            GeminiFile with file_uri and mime_type for Gemini to read server-side.
        """
        path = Path(document_path)
        if not path.exists():
            raise FileNotFoundError(f"Document not found: {document_path}")
        
        print(f"[DEBUG] Uploading to Gemini: {document_path}")
        
        file_metadata = upload_document_to_gemini(document_path)
        
        print(f"[DEBUG] Upload complete: {file_metadata.name}")
        print(f"[DEBUG] File URI: {file_metadata.uri}")
        print(f"[DEBUG] MIME type: {file_metadata.mime_type}")
        
        # Create GeminiFile - formats correctly for Gemini's file_data
        return GeminiFile(
            file_uri=file_metadata.uri,
            mime_type=file_metadata.mime_type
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
            document_path: Path to the document file.
            expected_type: Expected document type (e.g., 'w2', 'drivers_license').
            
        Returns:
            Prediction with is_valid and invalid_reasons.
        """
        print(f"[DEBUG] === Starting validation ===")
        print(f"[DEBUG] Application: {application_id}")
        print(f"[DEBUG] Document: {document_path}")
        print(f"[DEBUG] Expected type: {expected_type}")
        
        # Upload document to Gemini
        document = self._upload_document(document_path)
        
        # Run ReAct agent
        print(f"[DEBUG] Running ReAct agent...")
        result = self.agent(
            document=document,
            expected_type=expected_type,
            application_id=application_id,
        )
        
        print(f"[DEBUG] Result: is_valid={result.is_valid}")
        print(f"[DEBUG] Result: invalid_reasons={result.invalid_reasons}")
        
        return result
    
    def validate(
        self, 
        application_id: str, 
        document_path: str, 
        expected_type: str
    ) -> dict:
        """Validate a document and return a clean dict result.
        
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
            invalid_reasons = [invalid_reasons_raw] if invalid_reasons_raw else []
        
        return {
            "is_valid": is_valid,
            "invalid_reasons": invalid_reasons
        }
