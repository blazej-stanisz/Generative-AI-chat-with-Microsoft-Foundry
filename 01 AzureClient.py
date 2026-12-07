# pip install azure-ai-projects

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project_endpoint = "https://blazej-stanisz-5037-resource.services.ai.azure.com/api/projects/blazej-stanisz-5037"
project_client = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint=project_endpoint
)

print(project_client)
