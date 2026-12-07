# pip install openai azure-identity

from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)

openai_client = OpenAI(  
  base_url = "https://blazej-stanisz-5037-resource.openai.azure.com/openai/v1",  
  api_key=token_provider,
)

# Generate a response using the OpenAI-compatible client
response = openai_client.responses.create(
    model="DeepSeek-V4-Flash",  # Your model deployment name
    input="What is Microsoft Foundry?"
)

# Display the response
print(response.output_text)