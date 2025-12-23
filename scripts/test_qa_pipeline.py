"""Script to view QA pipeline interactions."""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import dspy
from config import Provider, init
from programs import QAPipeline


def main():
    # Initialize
    init(provider=Provider.GEMINI)
    
    # Run pipeline
    pipeline = QAPipeline()
    result = pipeline(question="why is sky blue?")
    
    # Show results
    print("\n" + "=" * 60)
    print("FINAL RESULT")
    print("=" * 60)
    print(f"Answer: {result.answer}")
    print(f"Verified: {result.is_correct}")
    
    # Show LLM interaction history
    print("\n" + "=" * 60)
    print("LLM INTERACTION HISTORY")
    print("=" * 60)
    dspy.inspect_history(n=3)


if __name__ == "__main__":
    main()


