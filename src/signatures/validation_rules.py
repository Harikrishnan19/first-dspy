"""Validation rules signature for document validation."""
import dspy


class ValidationRulesSignature(dspy.Signature):
    """Determine what fields to validate in a document based on its type.
    
    You are an expert in loan document validation. Given a document type,
    list the key fields/values that should be checked in the document.
    Provide hints for how each field might appear, but these are not restrictive.
    """
    
    document_type: str = dspy.InputField(
        desc="Type of document (e.g., 'w2', 'drivers_license', 'passport', 'pay_stub')"
    )
    
    fields_to_check: str = dspy.OutputField(
        desc="""JSON array of fields to check in the document. For each field include:
        - field: The standard name of the field to validate
        - hints: Example labels/variations (not restrictive, just common examples)
        - description: What this field represents and what to look for
        - severity: 'critical' or 'warning'
        
        Example for W-2:
        [
            {
                "field": "Employee Name",
                "hints": ["Employee's name", "Box e"],
                "description": "The full legal name of the employee as it appears on the document",
                "severity": "critical"
            },
            {
                "field": "Employer Name", 
                "hints": ["Company name", "Box c"],
                "description": "The employer or company name that issued this W-2",
                "severity": "critical"
            },
            {
                "field": "Wages",
                "hints": ["Box 1", "Total wages"],
                "description": "The total wages, tips, and other compensation amount",
                "severity": "critical"
            }
        ]"""
    )

