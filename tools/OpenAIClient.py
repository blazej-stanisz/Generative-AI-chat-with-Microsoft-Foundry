from openai import OpenAI
from dotenv import load_dotenv 
import os

load_dotenv()

class OpenAIClient:
    def __init__(self, api_key: str = os.getenv("API_KEY"), model: str = os.getenv("MODEL"), base_url: str = os.getenv("BASE_URL")):
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.api_key = api_key
        self.model = model
        self.base_url=base_url

    def getOpenAIClient(self):
        return self.client