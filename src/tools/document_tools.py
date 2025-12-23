"""Document tools for uploading documents to LLM."""
import dspy
from pathlib import Path


def upload_document(file_path: str) -> dspy.Image:
    """Upload document for LLM to analyze.
    
    Loads the document as a dspy.Image so the LLM can see it.
    Supports PDF, PNG, JPG, JPEG, WEBP.
    
    Args:
        file_path: Path to the document file.
        
    Returns:
        dspy.Image that the LLM can see and analyze.
        
    Example:
        upload_document("temp/w2.pdf") → <dspy.Image>
    """
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    suffix = path.suffix.lower()
    supported = [".pdf", ".png", ".jpg", ".jpeg", ".webp"]
    
    if suffix not in supported:
        raise ValueError(f"Unsupported file type: {suffix}. Supported: {supported}")
    
    # Load as dspy.Image for LLM vision
    return dspy.Image.from_file(str(path))

