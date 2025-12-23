"""Question-Answering signatures."""
import dspy


class BasicQA(dspy.Signature):
    """Answer questions with short, factual responses."""
    
    question: str = dspy.InputField(desc="The question to answer")
    answer: str = dspy.OutputField(desc="A concise, factual answer")


class DetailedQA(dspy.Signature):
    """Answer questions with reasoning and detailed responses."""
    
    question: str = dspy.InputField(desc="The question to answer")
    reasoning: str = dspy.OutputField(desc="Step-by-step reasoning process")
    answer: str = dspy.OutputField(desc="Final comprehensive answer")



