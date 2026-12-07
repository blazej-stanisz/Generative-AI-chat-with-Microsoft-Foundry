# pip install openai azure-identity

from openai import OpenAI
from dotenv import load_dotenv 
import os

load_dotenv()

openai_client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url="https://blazej-stanisz-5037-resource.openai.azure.com/openai/v1"
)

# Generate a response using the OpenAI-compatible client
response = openai_client.responses.create(
    model="DeepSeek-V4-Flash",  # Your model deployment name
    input="What is Microsoft Foundry?"
)

# Display the response
print(response.output_text)