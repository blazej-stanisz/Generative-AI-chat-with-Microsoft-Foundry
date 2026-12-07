# pip install openai azure-identity

from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    input="Explain machine learning in simple terms."
)

print(f"Response: {response.output_text}")
print(f"Response ID: {response.id}")
print(f"Tokens used: {response.usage.total_tokens}")
print(f"Status: {response.status}")