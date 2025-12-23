"""QA Bot Program - A simple question-answering bot."""
import dspy

from signatures import BasicQA, DetailedQA


class QABot(dspy.Module):
    """A question-answering bot that can use different reasoning modes."""
    
    def __init__(self, detailed: bool = False):
        """Initialize the QA Bot.
        
        Args:
            detailed: If True, uses chain-of-thought reasoning.
        """
        super().__init__()
        self.detailed = detailed
        
        if detailed:
            self.predictor = dspy.ChainOfThought(DetailedQA)
        else:
            self.predictor = dspy.Predict(BasicQA)
    
    def forward(self, question: str) -> dspy.Prediction:
        """Answer a question.
        
        Args:
            question: The question to answer.
            
        Returns:
            Prediction with answer (and reasoning if detailed=True).
        """
        return self.predictor(question=question)
    
    def ask(self, question: str, show_reasoning: bool = False) -> str:
        """Convenience method to ask a question and get the answer.
        
        Args:
            question: The question to ask.
            show_reasoning: If True and detailed mode, prints reasoning.
            
        Returns:
            The answer string.
        """
        result = self(question=question)
        
        if show_reasoning and self.detailed and hasattr(result, 'reasoning'):
            print(f"Reasoning: {result.reasoning}")
        
        return result.answer


