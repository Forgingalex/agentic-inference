import requests
import json

class OllamaLLM:
    """Wrapper to use locally running Ollama models."""
    
    def __init__(self, model_name="qwen2.5-coder:1.5b"):
        self.model_name = model_name
        self.url = "http://localhost:11434/api/chat"
        print(f"Using Ollama model: {model_name}")

    def generate(self, text, max_length=512):
        payload = {
            "model": self.model_name,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful assistant that solves math problems. Provide only the final answer or a very short explanation."
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            "stream": False,
            "options": {
                "num_predict": max_length,
                "temperature": 0.3
            }
        }

        try:
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
            return response.json()['message']['content']
        except Exception as e:
            return f"Error connecting to Ollama: {e}"