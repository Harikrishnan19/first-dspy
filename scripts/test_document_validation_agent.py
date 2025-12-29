#!/usr/bin/env python3
"""Test script for Document Validation Agent."""
import sys
import dspy
from dspy.utils.callback import BaseCallback
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from programs import DocumentValidationAgent


# Simple counter for LLM calls
call_count = 0

class CallCounter(BaseCallback):
    """Counts all LLM call attempts."""
    def on_lm_start(self, call_id, instance, inputs):
        global call_count
        call_count += 1
        print(f"[LLM Call #{call_count}]")


def main():
    global call_count
    
    # Agent configures Gemini internally - no init() needed
    agent = DocumentValidationAgent()
    
    # Register callback to count calls
    dspy.configure(callbacks=[CallCounter()])
    
    try:
        # Test validation
        result = agent.validate(
            application_id="c7d3f8a1-2e4b-4f9c-a6d8-1b3e5f7a9c2d",
            party_id="party-nelson-002-coborrower",
            document_path="temp/Nelson_Sebastian_2024W2.pdf",
            expected_document_type="w2",
            document_context={"taxReturnYear": "2024"}
        )
        
        print("\n" + "=" * 50)
        print("VALIDATION RESULT")
        print("=" * 50)
        print(f"Is Valid: {result['is_valid']}")
        print(f"Invalid Reasons: {result['invalid_reasons']}")
        
    except Exception as e:
        # print(f"\n❌ Error: {type(e).__name__}")
        print(f"Error: {e}")
    
    finally:
        print(f"\n📊 Total LLM calls attempted: {call_count}")


if __name__ == "__main__":
    main()
