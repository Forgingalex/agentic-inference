from models.ollama_llm import OllamaLLM

class BasicAgent:
    """Baseline agent that queries the Ollama model once."""
    
    def __init__(self, model_name="qwen2.5-coder:1.5b"):
        """Initialize the agent with an Ollama model.
        
        Args:
            model_name: Name of the model in Ollama (default: qwen2.5-coder:1.5b)
        """
        self.model = OllamaLLM(model_name)
    
    def answer(self, question):
        """Answer a question by querying the model once.
        
        Returns:
            Tuple of (answer string, number of inference steps)
        """
        answer = self.model.generate(question)
        return answer, 1