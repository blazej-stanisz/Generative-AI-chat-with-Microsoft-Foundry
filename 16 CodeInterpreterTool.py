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
print("\n-----------------------------\n")
print(response.output_text)
print("\n-----------------------------\n")

code_calls = [ item for item in response.output if item.type == "code_interpreter_call" ]

print("code_interpreter used:", bool(code_calls))

for i, call in enumerate(code_calls, start=1):
  print(f"\n--- Call #{i} (status: {call.status}) ---")
  print("Executed Python code:\n", call.code)

  outputs = getattr(call, "outputs", None) or getattr(call, "results", None)
  if outputs:
    print("Call result:", outputs)

print("\nFinal result:", response.output_text)
