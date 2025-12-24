"""Document tools for uploading documents to LLM."""
import dspy
from pathlib import Path
from dataclasses import dataclass
from typing import Any, Optional, Union

from dspy.adapters.types.base_type import Type


class GeminiFile(Type):
    """Custom DSPy type for Gemini uploaded files.
    
    This type formats file references for LiteLLM's 'file' content type,
    allowing files uploaded to Gemini File API to be passed to the LLM
    without LiteLLM trying to download them.
    
    Attributes:
        file_uri: The Gemini file URI (e.g., 'https://generativelanguage.googleapis.com/v1beta/files/abc123')
        mime_type: The MIME type of the file (e.g., 'application/pdf')
    
    Example:
        file = GeminiFile(
            file_uri="https://generativelanguage.googleapis.com/v1beta/files/abc123",
            mime_type="application/pdf"
        )
    """
    file_uri: str
    mime_type: str
    
    def format(self) -> list[dict[str, Any]]:
        """Format as LiteLLM file type - LiteLLM converts to Gemini file_data."""
        return [{
            "type": "file",
            "file": {
                "file_id": self.file_uri,
                "format": self.mime_type
            }
        }]
    
    def __repr__(self) -> str:
        return f"GeminiFile(file_uri='{self.file_uri}', mime_type='{self.mime_type}')"


@dataclass
class GeminiFileMetadata:
    """Metadata returned from Gemini file upload.
    
    Attributes:
        name: The unique identifier for the uploaded file (e.g., 'files/abc123').
        display_name: The original filename.
        mime_type: The MIME type of the file.
        size_bytes: The size of the file in bytes.
        state: The processing state ('PROCESSING', 'ACTIVE', 'FAILED').
        uri: The URI to access the file.
        expiration_time: When the file will be deleted (files expire after 48 hours).
    """
    name: str
    display_name: str
    mime_type: str
    size_bytes: int
    state: str
    uri: str
    expiration_time: Optional[str] = None
    
    def __str__(self) -> str:
        return (
            f"GeminiFile(name='{self.name}', display_name='{self.display_name}', "
            f"mime_type='{self.mime_type}', size={self.size_bytes} bytes, state='{self.state}')"
        )


def _is_gemini_model() -> bool:
    """Check if the current DSPy LM is a Gemini model."""
    try:
        lm = dspy.settings.lm
        if lm is None:
            return False
        # Check if model name contains 'gemini'
        model_name = getattr(lm, 'model', '') or ''
        return 'gemini' in model_name.lower()
    except Exception:
        return False


def upload_document_to_gemini(file_path: str) -> GeminiFileMetadata:
    """Upload a document to Gemini's File API.
    
    Uses google.genai.Client to upload files directly to Gemini.
    Files are stored for 48 hours and can be referenced in prompts.
    
    Args:
        file_path: Path to the document file.
        
    Returns:
        GeminiFileMetadata with file information including the URI
        that can be used to reference the file in prompts.
        
    Raises:
        ImportError: If google-genai is not installed.
        FileNotFoundError: If the file doesn't exist.
        
    Example:
        metadata = upload_document_to_gemini("temp/w2.pdf")
        print(metadata.uri)  # Use this URI in prompts
    """
    print(f"[DEBUG] upload_document_to_gemini: START - file_path={file_path}")
    path = Path(file_path)
    
    if not path.exists():
        print(f"[DEBUG] upload_document_to_gemini: ERROR - File not found")
        raise FileNotFoundError(f"File not found: {file_path}")
    
    try:
        from google import genai
        print(f"[DEBUG] upload_document_to_gemini: google.genai imported successfully")
    except ImportError:
        print(f"[DEBUG] upload_document_to_gemini: ERROR - google-genai not installed")
        raise ImportError(
            "google-genai package is required for Gemini file upload. "
            "Install it with: pip install google-genai"
        )
    
    print(f"[DEBUG] upload_document_to_gemini: Creating genai.Client...")
    client = genai.Client()
    print(f"[DEBUG] upload_document_to_gemini: Uploading file to Gemini API...")
    try:
        uploaded_file = client.files.upload(file=str(path))
        print(f"[DEBUG] upload_document_to_gemini: Upload SUCCESS - name={uploaded_file.name}")
    except Exception as e:
        print(f"[DEBUG] upload_document_to_gemini: Upload FAILED - {type(e).__name__}: {e}")
        raise
    
    return GeminiFileMetadata(
        name=uploaded_file.name,
        display_name=uploaded_file.display_name,
        mime_type=uploaded_file.mime_type,
        size_bytes=uploaded_file.size_bytes,
        state=str(uploaded_file.state),
        uri=uploaded_file.uri,
        expiration_time=str(uploaded_file.expiration_time) if uploaded_file.expiration_time else None,
    )


def upload_document(file_path: str) -> Union[GeminiFileMetadata, dspy.Image]:
    """Upload a document so you can see and analyze its contents.
    
    Args:
        file_path: Path to the document file (PDF, PNG, JPG, JPEG, WEBP).
        
    Returns:
        For Gemini models:
            GeminiFileMetadata with:
            - name: The file ID to reference this document
            - uri: URI to access the uploaded file  
            - mime_type: The document type (e.g., "application/pdf")
            - display_name: Original filename
            Use the file ID to process the document.
            
        For other models (OpenAI, Anthropic, Ollama):
            dspy.Image that the LLM can directly see and analyze.
        
    Example:
        doc = upload_document("temp/w2.pdf")
        # Gemini: doc.name = "files/abc123" (file ID for processing)
        # Others: doc is a dspy.Image the LLM can see directly
    """
    print(f"[DEBUG] upload_document: START - file_path={file_path}")
    path = Path(file_path)
    
    if not path.exists():
        print(f"[DEBUG] upload_document: ERROR - File not found: {file_path}")
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Check if using Gemini
    if _is_gemini_model():
        print(f"[DEBUG] upload_document: Using Gemini model, calling upload_document_to_gemini")
        result = upload_document_to_gemini(file_path)
        print(f"[DEBUG] upload_document: SUCCESS - Gemini file uploaded: {result.name}")
        return result
    
    # For non-Gemini models, use dspy.Image
    print(f"[DEBUG] upload_document: Using non-Gemini model, loading as dspy.Image")
    suffix = path.suffix.lower()
    supported = [".pdf", ".png", ".jpg", ".jpeg", ".webp"]
    
    if suffix not in supported:
        print(f"[DEBUG] upload_document: ERROR - Unsupported file type: {suffix}")
        raise ValueError(f"Unsupported file type: {suffix}. Supported: {supported}")
    
    # Load as dspy.Image for LLM vision
    result = dspy.Image.from_file(str(path))
    print(f"[DEBUG] upload_document: SUCCESS - Image loaded")
    return result

