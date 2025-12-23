"""Multi-step Q&A Pipeline."""
import dspy

from signatures import ClarifyQuestion, AnswerQuestion, VerifyAnswer

class QAPipeline(dspy.Module):
    """A multi-step Q&A pipeline: Clarify → Answer → Verify."""

    def __init__(self):
        super().__init__()
        self.clarifier = dspy.Predict(ClarifyQuestion)
        self.answerer = dspy.ChainOfThought(AnswerQuestion)
        self.verifier = dspy.Predict(VerifyAnswer)

    def forward(self, question: str) -> dspy.Prediction:
        #step 1: clarify the question
        step1 = self.clarifier(original_question=question)
        print(f"📝 Clarified: {step1.clarified_question}")

        #step 2: answer the clarified question
        step2 = self.answerer(question=step1.clarified_question)
        print(f"💡 Answer: {step2.answer}")

        #step 3: verify the answer
        step3 = self.verifier(question=step1.clarified_question, answer=step2.answer)
        print(f"✓ Verified: {step3.verification}")

        return dspy.Prediction(
            clarified_question=step1.clarified_question,
            answer=step2.answer,
            is_correct=step3.is_correct,
            verification=step3.verification
        )

    def inspect(self):
        dspy.inspect_history(n=3)