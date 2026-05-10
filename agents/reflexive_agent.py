import re
import logging
from typing import Tuple, Optional
from models.ollama_llm import OllamaLLM

# logging setup
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

class ReflexiveAgent:
    """
    An advanced Agentic Inference implementation.
    Uses a 'Critique-then-Correct' loop to improve reasoning accuracy.
    """
    
    def __init__(self, model_name: str = "qwen2.5-coder:1.5b", max_attempts: int = 3):
        self.model = OllamaLLM(model_name)
        self.max_attempts = max_attempts

    def _reflect(self, question: str, answer: str) -> Tuple[bool, str]:
        """
        The Agent performs self-critique. 
        It analyzes its previous answer for logical fallacies or calculation errors.
        """
        reflection_prompt = (
            f"Question: {question}\n"
            f"Draft Answer: {answer}\n\n"
            "Analyze the Draft Answer above. Is the math correct? Does it follow all instructions? "
            "If it is correct, respond with 'STATUS: CORRECT'. "
            "If there is an error, respond with 'STATUS: ERROR' followed by a brief explanation of the mistake."
        )
        
        reflection_output = self.model.generate(reflection_prompt)
        
        if "STATUS: CORRECT" in reflection_output.upper():
            return True, ""
        else:
            # extract the critique
            critique = reflection_output.replace("STATUS: ERROR", "").strip()
            return False, critique

    def answer(self, question: str) -> Tuple[str, int]:
        """
        Iterative reasoning loop with self-correction.
        """
        current_attempt_input = f"Solve this math problem. Provide a step-by-step explanation: {question}"
        num_steps = 0
        
        for attempt in range(self.max_attempts):
            num_steps += 1
            logger.info(f"Attempt {attempt + 1} for question...")
            
            # generate attempt
            draft_answer = self.model.generate(current_attempt_input)
            
            # self-reflection Step
            is_correct, critique = self._reflect(question, draft_answer)
            
            if is_correct:
                logger.info("Agent satisfied with answer. Returning.")
                return draft_answer, num_steps
            
            # preparation for retry (if failed reflection)
            logger.warning(f"Reflection found error: {critique}")
            current_attempt_input = (
                f"Question: {question}\n"
                f"Previous Attempt: {draft_answer}\n"
                f"Critique: {critique}\n\n"
                "Based on the critique, please re-solve the problem carefully. "
                "Ensure the final calculation is correct."
            )
            
        return draft_answer, num_steps