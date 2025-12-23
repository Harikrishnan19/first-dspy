"""Script to view QA interactions."""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from config import Provider, init
from programs import QABot


def main():
    # Initialize DSPy - choose provider with autocomplete!
    # Options: Provider.OLLAMA, Provider.GEMINI, Provider.OPENAI, Provider.ANTHROPIC
    init(provider=Provider.GEMINI)  # Using Gemini API
    
    # Create QA bots
    simple_bot = QABot(detailed=False)
    reasoning_bot = QABot(detailed=True)
    
    # Simple Q&A
    print("=" * 50)
    print("SIMPLE QA BOT")
    print("=" * 50)
    
    question1 = "What is the capital of France?"
    answer1 = simple_bot.ask(question1)
    print(f"Q: {question1}")
    print(f"A: {answer1}")
    
    # Q&A with reasoning
    print("\n" + "=" * 50)
    print("REASONING QA BOT (Chain of Thought)")
    print("=" * 50)
    
    question2 = "Why is the sky blue?"
    answer2 = reasoning_bot.ask(question2, show_reasoning=True)
    print(f"Q: {question2}")
    print(f"A: {answer2}")


if __name__ == "__main__":
    main()
