from models.base_llm import BaseLLM


class ReflexiveAgent:
    """Agent that reflects on its output and retries if uncertain."""
    
    def __init__(self, model_name="gpt2", max_attempts=3):
        """Initialize the agent with a language model.
        
        Args:
            model_name: HuggingFace model identifier (default: "gpt2")
            max_attempts: Maximum number of attempts (default: 3)
        """
        self.model = BaseLLM(model_name)
        self.max_attempts = max_attempts
    
    def _is_uncertain(self, question, answer):
        """Simple heuristic to check if the answer seems uncertain.
        
        Args:
            question: Original question
            answer: Generated answer
            
        Returns:
            True if the answer seems uncertain, False otherwise
        """
        uncertainty_keywords = ["i don't know", "i'm not sure", "maybe", "perhaps", 
                               "uncertain", "unclear", "not certain"]
        answer_lower = answer.lower()
        
        # Check for uncertainty keywords
        if any(keyword in answer_lower for keyword in uncertainty_keywords):
            return True
        
        # Check if answer is very short (likely incomplete)
        if len(answer.strip()) < 20:
            return True
        
        # Check if answer just repeats the question
        if question.lower().strip() in answer_lower[:len(question) + 50]:
            return True
        
        return False
    
    def answer(self, question):
        """Answer a question with reflection and retries if uncertain.
        
        Args:
            question: Input question string
            
        Returns:
            Tuple of (final answer string, number of inference steps)
        """
        current_question = question
        answer = None
        num_steps = 0
        
        for attempt in range(self.max_attempts):
            # Generate answer
            answer = self.model.generate(current_question)
            num_steps += 1
            
            # Check if answer seems certain
            if not self._is_uncertain(question, answer):
                return answer, num_steps
            
            # If uncertain and not last attempt, prepare for retry
            if attempt < self.max_attempts - 1:
                current_question = f"{question}\n\nPrevious attempt: {answer}\n\nPlease reconsider and provide a more confident answer."
        
        # Return final answer even if uncertain
        return answer, num_steps

