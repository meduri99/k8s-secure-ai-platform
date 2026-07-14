"""
RAG pipeline pattern for regulated-industry constraints:
- Data residency: enforce that both the embedding model and the
  vector store live in an approved Azure region before any call.
- PII redaction: strip common PII patterns before text is embedded
  or sent to the model, and log a redaction audit trail.
- Auditability: every retrieval is logged with document IDs used,
  not just the final answer, for compliance review.
"""

import logging
import os
import re
from dataclasses import dataclass, field

from azure.identity import DefaultAzureCredential
from azure.ai.inference import ChatCompletionsClient, EmbeddingsClient
from azure.ai.inference.models import SystemMessage, UserMessage

logger = logging.getLogger("rag_pipeline")

APPROVED_REGIONS = {"eastus", "eastus2", "centralus"}

PII_PATTERNS = [
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),          # SSN
    re.compile(r"\b\d{16}\b"),                      # card number
    re.compile(r"\b\d{9}\b"),                        # routing number
]


@dataclass
class RetrievedDoc:
    doc_id: str
    text: str
    score: float


@dataclass
class RagAuditLog:
    query_redacted: str
    doc_ids_used: list[str] = field(default_factory=list)
    region_verified: bool = False


def redact_pii(text: str) -> str:
    redacted = text
    for pattern in PII_PATTERNS:
        redacted = pattern.sub("[REDACTED]", redacted)
    return redacted


def assert_region_compliance(embedding_region: str, vector_store_region: str) -> None:
    if embedding_region not in APPROVED_REGIONS or vector_store_region not in APPROVED_REGIONS:
        raise RuntimeError(
            f"Data residency violation: embedding_region={embedding_region}, "
            f"vector_store_region={vector_store_region}, approved={APPROVED_REGIONS}"
        )


class RegulatedRagPipeline:
    def __init__(self):
        self.credential = DefaultAzureCredential()
        self.embedding_client = EmbeddingsClient(
            endpoint=os.environ["AI_FOUNDRY_EMBEDDING_ENDPOINT"],
            credential=self.credential,
        )
        self.chat_client = ChatCompletionsClient(
            endpoint=os.environ["AI_FOUNDRY_CHAT_ENDPOINT"],
            credential=self.credential,
        )
        self.embedding_region = os.environ.get("EMBEDDING_REGION", "eastus")
        self.vector_store_region = os.environ.get("VECTOR_STORE_REGION", "eastus")

    def retrieve(self, query: str, top_k: int = 5) -> list[RetrievedDoc]:
        """Stub: replace with your vector store client (Cosmos DB Vector
        Search, Azure AI Search, etc). Kept here to show the audit
        boundary clearly."""
        raise NotImplementedError("Wire up your vector store client here")

    def answer(self, user_query: str) -> tuple[str, RagAuditLog]:
        assert_region_compliance(self.embedding_region, self.vector_store_region)

        redacted_query = redact_pii(user_query)
        audit = RagAuditLog(query_redacted=redacted_query, region_verified=True)

        docs = self.retrieve(redacted_query)
        audit.doc_ids_used = [d.doc_id for d in docs]

        context = "\n\n".join(f"[{d.doc_id}] {d.text}" for d in docs)

        response = self.chat_client.complete(
            model="gpt-4o-mini",
            messages=[
                SystemMessage(
                    content=(
                        "Answer only from the provided context. "
                        "Cite document IDs in brackets. "
                        "If the answer isn't in the context, say so."
                    )
                ),
                UserMessage(content=f"Context:\n{context}\n\nQuestion: {redacted_query}"),
            ],
        )

        answer_text = response.choices[0].message.content
        logger.info("RAG query answered", extra={"audit": audit.__dict__})
        return answer_text, audit
