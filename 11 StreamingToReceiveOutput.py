from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

stream = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    input="Write a short story about a robot learning to paint.",
    stream=True
)

for event in stream:
    print(event, end="", flush=True)