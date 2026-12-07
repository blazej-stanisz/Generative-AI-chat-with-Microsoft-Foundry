from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are a helpful AI assistant that answers questions clearly and concisely.",
    input="Write a creative story about AI.",
    temperature=0.8,  # Higher temperature for more creativity
    max_output_tokens=200  # Limit response length
)

print(response.output_text)