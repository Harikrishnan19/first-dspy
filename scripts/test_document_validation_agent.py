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
            application_id="LOAN-2024-001",
            document_path="temp/w2_fake.pdf",
            expected_type="w2"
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
