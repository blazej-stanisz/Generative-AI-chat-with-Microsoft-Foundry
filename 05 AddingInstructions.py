from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are a helpful AI assistant that answers questions clearly and concisely.",
    input="Explain neural networks."
)

print(response.output_text)