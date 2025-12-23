#!/usr/bin/env python3
"""Simple test script for Document Validator Agent."""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from config import init, Provider
from programs import DocumentValidatingAgent


def main():
    # Initialize with Gemini (vision-capable)
    init(Provider.GEMINI)
    
    # Create agent
    agent = DocumentValidatingAgent()
    
    # Test validation
    result = agent.validate(
        application_id="LOAN-2024-001",
        document_path="temp/Nelson_Sebastian_2024W2.pdf",
        expected_type="w2"
    )
    
    print("\n" + "=" * 50)
    print("VALIDATION RESULT")
    print("=" * 50)
    print(f"Is Valid: {result['is_valid']}")
    print(f"Invalid Reasons: {result['invalid_reasons']}")


if __name__ == "__main__":
    main()
