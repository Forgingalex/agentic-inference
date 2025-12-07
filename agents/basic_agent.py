from models.base_llm import BaseLLM


class BasicAgent:
    """Baseline agent that queries the model once and returns the answer."""
    
    def __init__(self, model_name="gpt2"):
        """Initialize the agent with a language model.
        
        Args:
            model_name: HuggingFace model identifier (default: "gpt2")
        """
        self.model = BaseLLM(model_name)
    
    def answer(self, question):
        """Answer a question by querying the model once.
        
        Args:
            question: Input question string
            
        Returns:
            Tuple of (answer string, number of inference steps)
        """
        answer = self.model.generate(question)
        return answer, 1

