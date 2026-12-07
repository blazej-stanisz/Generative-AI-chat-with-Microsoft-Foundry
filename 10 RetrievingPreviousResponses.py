from tools.OpenAIClient import OpenAIClient

openai_client = OpenAIClient()

try:   

    # Retrieve a previous response
    response_id = "resp_0a0656a37b717338006b16e766035887d18fcb13e612925e4d"  # Example ID
    previous_response = openai_client.getOpenAIClient().responses.retrieve(response_id)

    print(f"Previous response: {previous_response.output_text}")

except Exception as ex:
    print(f"Error: {ex}")