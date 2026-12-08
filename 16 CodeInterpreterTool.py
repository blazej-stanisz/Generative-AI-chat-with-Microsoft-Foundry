from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

# Get response using the code_interpreter tool
response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are an AI assistant that provides information. Use the python tool to run code for math problems.",
    input="What is the square root of 16?",
    tools=[{"type": "code_interpreter",
            "container": {"type": "auto"}}]
)
print(response.output_text)