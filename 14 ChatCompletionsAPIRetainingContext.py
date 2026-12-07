from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

# Initial messages
conversation_messages=[
    {
        "role": "system",
        "content": "You are a helpful AI assistant that answers questions and provides information."
    }
]

# Add the first user message
conversation_messages.append(
    {"role": "user",
    "content": "When was Microsoft founded?"}
)

# Get a completion
completion = openai_client.getOpenAIClient().chat.completions.create(
    model=openai_client.model,
    messages=conversation_messages
)
assistant_message = completion.choices[0].message.content
print("Assistant:", assistant_message)

# Append the response to the conversation
conversation_messages.append(
    {"role": "assistant", "content": assistant_message}
)

# Add the next user message
conversation_messages.append(
    {"role": "user",
    "content": "Who founded it?"}
)

# Get a completion
completion = openai_client.getOpenAIClient().chat.completions.create(
    model=openai_client.model,
    messages=conversation_messages
)
assistant_message = completion.choices[0].message.content
print("Assistant:", assistant_message)

# and so on...