"""
Sample pattern for calling an Azure AI Foundry model endpoint from a
workload running on AKS, authenticating via Workload Identity
(DefaultAzureCredential picks up the federated token automatically --
no API key stored in the cluster).
"""

import os
import logging

from azure.identity import DefaultAzureCredential
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage

logger = logging.getLogger("foundry_client")


class FoundryClient:
    def __init__(self, endpoint: str | None = None):
        self.endpoint = endpoint or os.environ["AI_FOUNDRY_ENDPOINT"]
        # DefaultAzureCredential automatically uses the Workload Identity
        # federated token when AZURE_CLIENT_ID / AZURE_TENANT_ID /
        # AZURE_FEDERATED_TOKEN_FILE are set by the AKS webhook.
        self.credential = DefaultAzureCredential()
        self.client = ChatCompletionsClient(
            endpoint=self.endpoint,
            credential=self.credential,
        )

    def ask(self, system_prompt: str, user_prompt: str, model: str = "gpt-4o-mini") -> str:
        try:
            response = self.client.complete(
                model=model,
                messages=[
                    SystemMessage(content=system_prompt),
                    UserMessage(content=user_prompt),
                ],
            )
            return response.choices[0].message.content
        except Exception:
            logger.exception("AI Foundry call failed")
            raise


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    client = FoundryClient()
    answer = client.ask(
        system_prompt="You are a platform architecture assistant.",
        user_prompt="Summarize the benefits of Workload Identity on AKS in two sentences.",
    )
    print(answer)
