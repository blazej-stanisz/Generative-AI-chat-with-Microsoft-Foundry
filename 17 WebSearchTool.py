from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

# Get response using the web_search tool
response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are an AI assistant. Use web search when current information is required.",
    input="What are three major announcements from Microsoft Build this week?",
    tools=[{"type": "web_search"}]
)

print(response.output_text)