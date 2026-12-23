# System message: Instructions that define the model's behavior, role, and constraints.
# User message: The question or input from the user.
# Assistant message: Previous model responses, used in multi-turn conversations.
# Examples: Sample input/output pairs that demonstrate the expected response format.

## System message:
# Define the assistant's role and boundaries.
# Set the tone and communication style.
# Specify output formats, such as JSON or bullet points.
# Add safety and quality constraints for your scenario.

## Persona pattern
# You're a seasoned marketing professional writing for technical customers.

## Format template pattern
# Format the result to show:
# - Hotel name
# - Location
# - Star rating
# - Price range per night

## Chain-of-thought pattern
# Which hotel is best for a family of four? Take a step-by-step approach: 
# consider room size, amenities for children, location, and price.

## Few-shot learning pattern
# Classify the following customer messages:

# Message: "I need to change my flight to Rome"
# Category: Booking change

# Message: "What's the weather like in Bali in March?"
# Category: Travel information

# Message: "Can I get a refund for my cancelled tour?"
# Category:

## Use clear syntax and delimiters
# use delimiters like ---, Markdown headings, or XML tags to separate them. Clear boundaries help the model distinguish instructions from content and reduce the chance of misinterpretation.

## Configure model parameters
# Temperature: Controls the randomness of the output.
# A higher value (for example, 0.7) produces more creative and varied responses, while a lower value (for example, 0.2) produces more focused and deterministic responses.

# Top_p: Also controls randomness, but in a different way. 
# It limits the model to a subset of the most probable next tokens. For example, a top_p of 0.9 means the model considers only the top 90% of probable tokens.

from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

response = openai_client.getOpenAIClient().responses.create(
    model=openai_client.model,
    instructions="You are a friendly travel advisor for Margie's Travel." +
                    "Answer only questions related to travel, hotels, and trip planning." +
                    "Use a warm, conversational tone." +
                    "If you don't have enough information to answer, ask a clarifying question." +
                    "Format hotel recommendations as a bulleted list with the hotel name, location, and price range.",
    input="Which hotel is best for a family of four in Paris? Take a step-by-step approach: consider room size, amenities for children, location, and price.",
    temperature=0.8,  # Higher temperature for more creativity
    #max_output_tokens=2000  # Limit response length
    top_p=0.9  # Limit to the top 90% of probable tokens
)

print(response.output_text)