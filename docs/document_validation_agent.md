# Document Validation Agent

A DSPy-powered ReAct agent that validates loan documents against application data using Google Gemini.

## Overview

The DocumentValidationAgent uses a multi-step reasoning approach (ReAct) to:
1. Verify document authenticity
2. Check document type
3. Compare document fields against loan application data
4. Return validation results with detailed reasons

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    DocumentValidationAgent                       │
├─────────────────────────────────────────────────────────────────┤
│  Inputs:                                                         │
│  • application_id    → Loan application identifier               │
│  • party_id          → Specific borrower/co-borrower to validate │
│  • document_path     → Path to PDF/image file                    │
│  • expected_document_type → "w2", "pay_stub", "bank_statement"   │
│  • document_context  → {"taxReturnYear": "2024"}                 │
├─────────────────────────────────────────────────────────────────┤
│  Flow:                                                           │
│  1. Upload document to Gemini File API                           │
│  2. ReAct agent reasons through 4-step validation workflow       │
│  3. Agent calls fetch_loan_data() tool as needed                 │
│  4. Returns is_valid + invalid_reasons                           │
├─────────────────────────────────────────────────────────────────┤
│  Outputs:                                                        │
│  • is_valid: bool                                                │
│  • invalid_reasons: list[str]  (empty if valid)                  │
└─────────────────────────────────────────────────────────────────┘
```

## Validation Workflow (The Prompt)

The agent follows this 4-step workflow defined in the signature:

### Step 1 — Document Type Verification
- Examine the document visually
- Identify the actual document type (W-2, pay stub, bank statement, etc.)
- **INVALID immediately** if type doesn't match `expected_document_type`

### Step 2 — Authenticity Check
- Check if the document looks legitimate for its type
- Look for signs of tampering, forgery, or fabrication
- **INVALID** with `"SUSPECTED_FRAUD: [reason]"` if suspicious

### Step 3 — Fetch Application Data
- Call `fetch_loan_data(application_id)` tool
- Extract **only** the data for the specified `party_id`
- **INVALID** with `"Party not found"` if party doesn't exist
- Use `document_context` for matching criteria (e.g., tax year)

### Step 4 — Field-by-Field Comparison
- Compare document fields against party's application data
- Apply matching tolerances (see below)
- Track mismatches with specific details

## Matching Tolerances

| Field Type | Tolerance |
|------------|-----------|
| SSN / Account Numbers | Last 4 digits must match **exactly** |
| Income / Financial Amounts | Within **10%** tolerance |
| IDs (license, passport) | Must **not be expired** |
| Document Period | Must match `document_context` |
| Names, Addresses, Employer | Reasonable tolerance for formatting, case, abbreviations |

## Handling Edge Cases

### Missing Application Data
- Do **NOT** invent or assume values
- Do **NOT** mark invalid just because data is missing
- Skip validation for that field
- Note: `"SKIPPED: [field] - not available in application data"`

### Output Format
- `invalid_reasons`: Empty list `[]` if valid
- When invalid: Up to 5 most important issues, prioritizing:
  1. Fraud indicators
  2. Critical field mismatches
  3. Minor issues

## Test Results

### Test 1: Valid Document (Correct Party)
```
Application: c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d
Party: party-nelson-001
Document: Nelson_Sebastian_2024W2.pdf
Expected: w2

Result: ✅ VALID
Invalid Reasons: []
LLM Calls: 4
```

### Test 2: Invalid Document (Wrong Party)
```
Application: c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d
Party: party-nelson-002-coborrower
Document: Nelson_Sebastian_2024W2.pdf
Expected: w2

Result: ❌ INVALID
Invalid Reasons: 
  - "Document does not belong to party-nelson-002-coborrower. 
     The W-2 is for 'Nelson Bighetti' (SSN ending 1111) from 
     'Lil Sebastian Team', while party-nelson-002-coborrower 
     is 'Sebastian Perkins' (SSN ending 2222) from 
     'Pawnee Parks Department'."
LLM Calls: 4
```

## Usage

```python
from programs import DocumentValidationAgent

agent = DocumentValidationAgent()

result = agent.validate(
    application_id="c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
    party_id="party-nelson-001",
    document_path="temp/Nelson_Sebastian_2024W2.pdf",
    expected_document_type="w2",
    document_context={"taxReturnYear": "2024"}
)

print(result["is_valid"])        # True or False
print(result["invalid_reasons"]) # [] or list of issues
```

## File Structure

```
src/
├── signatures/
│   └── document_validation_agent.py  # The prompt (DSPy Signature)
├── programs/
│   └── document_validation_agent.py  # The agent (DSPy Module)
├── tools/
│   └── loan_tools.py                 # fetch_loan_data() tool
└── utils/
    └── gemini_upload.py              # Gemini file upload utility
```

## Dependencies

- `dspy` — DSPy framework
- `google-genai` — Gemini SDK for file uploads
- `python-dotenv` — Environment variable management

## Environment Variables

```bash
GOOGLE_API_KEY=your-gemini-api-key
```

