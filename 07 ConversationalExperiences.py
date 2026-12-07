from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

# First turn in the conversation
input1 = "What is machine learning?"
response1 = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are a helpful AI assistant that explains technology concepts clearly.",
    input=input1
)

print("User:", input1)
print("Assistant:", response1.output_text)

# Continue the conversation
input2 = "Can you give me an example?"
response2 = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are a helpful AI assistant that explains technology concepts clearly.",
    input=input2,
    previous_response_id=response1.id
)

print("User:", input2)
print("Assistant:", response2.output_text)