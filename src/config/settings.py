"""DSPy configuration and settings."""
from enum import Enum

import dspy
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Provider(Enum):
    """Available LLM providers."""
    OLLAMA = "ollama"
    GEMINI = "gemini"
    OPENAI = "openai"
    ANTHROPIC = "anthropic"


# Pre-configured models - use these directly in your code
class Models:
    """Available language models."""
    
    # Local (Ollama - free!) - Great for development
    llama = dspy.LM("ollama_chat/llama3.2", api_base="http://localhost:11434")
    mistral = dspy.LM("ollama_chat/mistral", api_base="http://localhost:11434")
    
    # Google Gemini (free tier available!)
    gemini_flash = dspy.LM("gemini/gemini-2.5-flash")            # Fast, recommended
    gemini_flash_lite = dspy.LM("gemini/gemini-2.5-flash-lite")  # Fastest, cheapest
    gemini_pro = dspy.LM("gemini/gemini-2.5-pro")                # Most powerful
    
    # OpenAI (paid)
    gpt_4o_mini = dspy.LM("openai/gpt-4o-mini")       # Fast, cheap
    gpt_4o = dspy.LM("openai/gpt-4o")                 # Powerful
    
    # Anthropic (paid)
    claude_haiku = dspy.LM("anthropic/claude-3-haiku-20240307")      # Fast
    claude_sonnet = dspy.LM("anthropic/claude-3-5-sonnet-20241022")  # Powerful
    

# Mapping of providers to their default models
_PROVIDER_MODELS = {
    Provider.OLLAMA: (Models.llama, "Ollama (local)"),
    Provider.GEMINI: (Models.gemini_flash_lite, "Gemini 2.5 Flash Lite"),  # Using lite to avoid quota issues
    Provider.OPENAI: (Models.gpt_4o_mini, "OpenAI GPT-4o-mini"),
    Provider.ANTHROPIC: (Models.claude_haiku, "Claude Haiku"),
}


def init(provider: Provider = Provider.OLLAMA) -> None:
    """Initialize DSPy with a default model.
    
    Args:
        provider: The LLM provider to use.
        
    Example:
        >>> init(Provider.GEMINI)
        ✓ DSPy initialized with Gemini Flash
    """
    model, name = _PROVIDER_MODELS[provider]
    dspy.configure(lm=model)
    print(f"✓ DSPy initialized with {name}")
