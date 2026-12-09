from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

# Create vector store and upload a file
vector_store = openai_client.getOpenAIClient().vector_stores.create(name="policy-docs")
openai_client.getOpenAIClient().vector_stores.files.upload_and_poll(
    vector_store_id=vector_store.id,
    file=open("docs/Corporate Travel & Expense Policy.pdf", "rb")
)

# Get response using the file_search tool
response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are an AI assistant that provides information from HR policy documents.",
    input="What's the maximum amount I can claim for a taxi ride?",
    tools=[{
        "type": "file_search",
        "vector_store_ids": [vector_store.id]
    }],
    include=["file_search_call.results"]
)
print(response.output_text)