
from tools.OpenAIClient import OpenAIClient
from openai import AsyncOpenAI
import asyncio

openai_client = OpenAIClient()

client = AsyncOpenAI(
    base_url=openai_client.base_url,
    api_key=openai_client.api_key,
)

async def ask(prompt):
    response = await client.responses.create(
        model=openai_client.model,
        input=prompt
    )
    return response.output_text

async def main():
    # Issue three requests concurrently instead of one after another
    prompts = [
        "Explain quantum computing briefly.",
        "Summarize the benefits of async I/O.",
        "Give a one-sentence definition of machine learning."
    ]
    results = await asyncio.gather(*(ask(p) for p in prompts))
    for prompt, output in zip(prompts, results):
        print(f"Q: {prompt}\nA: {output}\n")

asyncio.run(main())