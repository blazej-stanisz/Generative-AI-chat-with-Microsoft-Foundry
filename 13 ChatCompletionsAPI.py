from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

completion = openai_client.getOpenAIClient().chat.completions.create(
    model=openai_client.model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "When was Microsoft founded?"}
    ]
)

print(completion.choices[0].message.content)