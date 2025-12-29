"""Utilities for uploading files to Gemini File API."""
from pathlib import Path
from typing import Any

from dspy.adapters.types.base_type import Type
from google import genai


class GeminiFile(Type):
    """Custom DSPy type for Gemini uploaded files.
    
    This type formats file references for LiteLLM's 'file' content type,
    allowing files uploaded to Gemini File API to be passed to the LLM
    without LiteLLM trying to download them.
    
    Attributes:
        file_uri: The Gemini file URI
        mime_type: The MIME type of the file (e.g., 'application/pdf')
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


def upload_file_for_gemini(file_path: str) -> GeminiFile:
    """Upload a file to Gemini and return a GeminiFile ready for LLM input.
    
    Files are stored on Gemini's servers for 48 hours.
    
    Args:
        file_path: Path to the document file (PDF, PNG, JPG, etc.)
        
    Returns:
        GeminiFile ready to pass to a DSPy signature as input.
        
    Raises:
        FileNotFoundError: If the file doesn't exist.
    """
    print(f"[DEBUG] upload_file_for_gemini: START - file_path={file_path}")
    path = Path(file_path)
    
    if not path.exists():
        print(f"[DEBUG] upload_file_for_gemini: ERROR - File not found")
        raise FileNotFoundError(f"File not found: {file_path}")
    
    print(f"[DEBUG] upload_file_for_gemini: Uploading to Gemini API...")
    try:
        client = genai.Client()
        uploaded_file = client.files.upload(file=str(path))
        print(f"[DEBUG] upload_file_for_gemini: SUCCESS - {uploaded_file.name}")
        print(f"[DEBUG] File URI: {uploaded_file.uri}")
        print(f"[DEBUG] MIME type: {uploaded_file.mime_type}")
    except Exception as e:
        print(f"[DEBUG] upload_file_for_gemini: FAILED - {type(e).__name__}: {e}")
        raise
    
    return GeminiFile(
        file_uri=uploaded_file.uri,
        mime_type=uploaded_file.mime_type
    )
