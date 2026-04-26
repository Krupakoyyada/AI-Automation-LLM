import requests
import json

class AIEngine:
    def __init__(self, model="phi"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def generate_insights(self, prompt):
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(self.url, json=payload)

        if response.status_code == 200:
            return response.json()["response"]
        else:
            return f"Error: {response.text}"