from transformers import AutoTokenizer, AutoModelForCausalLM
import torch


class BaseLLM:
    """Simple wrapper around a HuggingFace language model."""
    
    def __init__(self, model_name="gpt2"):
        """Initialize the model and tokenizer.
        
        Args:
            model_name: HuggingFace model identifier (default: "gpt2")
        """
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        
        # Set pad token if not present
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
    
    def generate(self, text, max_length=100):
        """Generate text from the input.
        
        Args:
            text: Input text string
            max_length: Maximum length of generated sequence
            
        Returns:
            Generated text string
        """
        inputs = self.tokenizer(text, return_tensors="pt")
        
        with torch.no_grad():
            outputs = self.model.generate(
                inputs.input_ids,
                max_length=max_length,
                pad_token_id=self.tokenizer.pad_token_id
            )
        
        generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return generated_text

