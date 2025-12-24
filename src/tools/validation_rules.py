"""Validation rules tool - uses LLM to determine what to check in a document."""
import dspy

from signatures.validation_rules import ValidationRulesSignature


# LLM predictor for generating validation rules
_rules_generator = dspy.ChainOfThought(ValidationRulesSignature)


def get_validation_rules(document_type: str) -> str:
    """Get the fields to check in a document based on its type.
    
    Uses LLM to determine what fields should be validated in the document.
    Returns hints for finding each field, but the validator should use
    semantic understanding to locate fields even with different labels.
    
    Args:
        document_type: Type of document (e.g., 'w2', 'passport', 'drivers_license').
        
    Returns:
        JSON string with array of fields to check.
        The 'hints' are examples, not restrictions - the validator should
        find the field regardless of exact label used in the document.
        
    Example:
        get_validation_rules("w2") → 
        '[
            {
                "field": "Employee Name",
                "hints": ["Employee name", "Box e"],
                "description": "Full legal name of the employee",
                "severity": "critical"
            }
        ]'
    """
    print(f"[DEBUG] get_validation_rules: START - document_type={document_type}")
    print(f"[DEBUG] get_validation_rules: Calling LLM to generate validation rules...")
    try:
        result = _rules_generator(document_type=document_type)
        print(f"[DEBUG] get_validation_rules: SUCCESS - Got rules from LLM")
        return result.fields_to_check
    except Exception as e:
        print(f"[DEBUG] get_validation_rules: ERROR - {type(e).__name__}: {e}")
        raise
