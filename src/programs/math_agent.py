"""Math Agent - An agent that solves math problems using tools."""
import dspy

from tools import calculator


class MathAgent(dspy.Module):
    """An agent that uses a calculator to solve math problems.
    
    This agent can:
    - Understand math word problems
    - Decide when to use the calculator
    - Perform calculations
    - Explain its reasoning
    
    Example:
        agent = MathAgent()
        result = agent.solve("What is 15% of 847?")
        print(result)  # "127.05"
    """
    
    def __init__(self, max_iters: int = 5):
        """Initialize the Math Agent.
        
        Args:
            max_iters: Maximum number of reasoning steps.
        """
        super().__init__()
        self.agent = dspy.ReAct(
            signature="question -> answer",
            tools=[calculator],
            max_iters=max_iters,
        )
    
    def forward(self, question: str) -> dspy.Prediction:
        """Process a math question.
        
        Args:
            question: The math problem to solve.
            
        Returns:
            Prediction containing the answer.
        """
        return self.agent(question=question)
    
    def solve(self, question: str) -> str:
        """Convenience method to solve a problem and get the answer.
        
        Args:
            question: The math problem to solve.
            
        Returns:
            The answer as a string.
        """
        result = self(question=question)
        return result.answer

