"""Test the Math Agent."""
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import dspy
from config import Provider, init
from programs import MathAgent


def main():
    # Initialize DSPy
    init(provider=Provider.GEMINI)
    
    # Create the agent
    agent = MathAgent()
    
    # Test questions (limited to avoid rate limits)
    questions = [
        "What is 15% of 847?",
    ]
    
    print("=" * 60)
    print("MATH AGENT TEST")
    print("=" * 60)
    
    for q in questions:
        print(f"\n📝 Question: {q}")
        try:
            answer = agent.solve(q)
            print(f"✅ Answer: {answer}")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    # Show agent's reasoning process
    print("\n" + "=" * 60)
    print("AGENT REASONING HISTORY")
    print("=" * 60)
    dspy.inspect_history(n=len(questions))


if __name__ == "__main__":
    main()

