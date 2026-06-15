from environment.EmailState import EmailState
import requests
import os
from dotenv import load_dotenv

model_name = "sentence-transformers/all-MiniLM-L6-v2"


class Encoder:
    def __init__(self):
        load_dotenv()

        self.hf_token = os.getenv("HF_TOKEN")
        if not self.hf_token:
            raise ValueError("HF_TOKEN not found in environment variables")

        self.headers = {
            "Authorization": f"Bearer {self.hf_token}"
        }

        self.api_url = f"https://api-inference.huggingface.co/pipeline/feature-extraction/{model_name}"

    # 1. EmailState → dict
    def convert_email_state_to_dict(self, email_state: EmailState):
        return {
            "sender": email_state.sender,
            "subject": email_state.subject,
            "label": email_state.label,
            "message": email_state.message,
            "timestamp": email_state.timestamp,
            "persona": email_state.persona,
            "thread_id": email_state.thread_id,
        }

    # 2. dict → canonical string
    def convert_dict_to_string(self, data: dict):
        parts = []
        for key, value in data.items():
            parts.append(f"{key}: {value}")
        return "\n".join(parts)

    # 3. string → embedding
    def get_embedding(self, text: str):
        response = requests.post(
            self.api_url,
            headers=self.headers,
            json={"inputs": text}
        )

        if response.status_code == 200:
            return response.json()

        raise RuntimeError(
            f"HuggingFace API error {response.status_code}: {response.text}"
        )

    # full pipeline helper
    def encode(self, email_state: EmailState):
        data = self.convert_email_state_to_dict(email_state)
        text = self.convert_dict_to_string(data)
        embedding = self.get_embedding(text)
        return embedding