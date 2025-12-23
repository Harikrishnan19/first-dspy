"""Pipeline signatures for multi-step Q&A."""
import dspy


class ClarifyQuestion(dspy.Signature):
    """Clarify and improve a question."""
    
    original_question: str = dspy.InputField(desc="The original question")
    clarified_question: str = dspy.OutputField(desc="A clearer version of the question")


class AnswerQuestion(dspy.Signature):
    """Answer a clarified question."""
    
    question: str = dspy.InputField(desc="The clarified question")
    answer: str = dspy.OutputField(desc="The answer")


class VerifyAnswer(dspy.Signature):
    """Verify if an answer is correct."""
    
    question: str = dspy.InputField(desc="The question")
    answer: str = dspy.InputField(desc="The proposed answer")
    is_correct: bool = dspy.OutputField(desc="Whether the answer is correct")
    verification: str = dspy.OutputField(desc="Explanation of verification")