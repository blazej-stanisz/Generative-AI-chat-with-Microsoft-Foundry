from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

# Get response using the web_search tool
response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are an AI assistant. Use web search when current information is required.",
    input="What are three major announcements from Microsoft Build this week?",
    tools=[{"type": "web_search"}]
)

print("\n-----------------------------\n")
print(response.output_text)
print("\n-----------------------------\n")

# 1. Filter web_search calls from the output list
web_calls = [
    item for item in response.output if item.type == "web_search_call"
]

print("Was web_search used:", bool(web_calls))

# 2. Print details for each search call
for i, call in enumerate(web_calls, start=1):
  print(f"\n--- Search #{i} (status: {call.status}) ---")

  # Depending on the SDK version, query details are in the 'action' field
  action = getattr(call, "action", None)
  if action:
    print("Action details:", action)

# 3. Optional: extract cited URLs from the final message
citations = []
for item in response.output:
  if item.type == "message":
    for content in item.content:
      for ann in getattr(content, "annotations", []) or []:
        if ann.type == "url_citation":
          citations.append((ann.title, ann.url))

if citations:
  print("\nSources used:")
  for title, url in set(citations):
    print(f"- {title}: {url}")

print("\nFinal response:", response.output_text)