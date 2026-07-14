# k8s-secure-ai-platform

> Production-pattern reference implementations for running secure, multi-tenant AI workloads on Azure Kubernetes Service — bridging platform engineering (AKS, Istio, KEDA) with AI infrastructure (AI Foundry, MCP, RAG) and Zero Trust security (SC-100 patterns).

## Why this repo

- **Platform-first, not AI-only.** Most AI portfolios stop at calling a model API. This repo solves the platform problems underneath: autoscaling inference workloads, mesh security for model endpoints, identity-based access to AI services.
- **Regulated-industry lens.** Patterns here assume constraints common in banking/financial services: data residency, workload identity instead of static secrets, auditable pipelines.
- **Same operating model, both directions.** The Kubernetes patterns used for traditional microservices (Istio, KEDA, Hazelcast) are extended, not replaced, when AI workloads enter the picture.

## Architecture

_Diagram coming soon — see [`04-reference-diagrams/`](04-reference-diagrams/)._

## Project index

| Project | Category | What it demonstrates | Key tech | Status |
|---|---|---|---|---|
| [aks-baseline](01-cloudnative-platform/aks-baseline/) | Cloud-Native | Hardened AKS provisioning | Terraform, Azure Policy | Sample added |
| [istio-mesh-patterns](01-cloudnative-platform/istio-mesh-patterns/) | Cloud-Native | Zero-trust service mesh | Istio | Sample added |
| [keda-autoscaling](01-cloudnative-platform/keda-autoscaling/) | Cloud-Native | Event-driven scaling | KEDA | Sample added |
| [hazelcast-on-aks](01-cloudnative-platform/hazelcast-on-aks/) | Cloud-Native | Distributed in-memory data grid ops | Hazelcast IMDG | Sample added |
| [ai-foundry-aks-integration](02-ai-infrastructure/ai-foundry-aks-integration/) | AI Infrastructure | Consuming AI Foundry endpoints from AKS | Azure AI Foundry | Sample added |
| [mcp-server-on-aks](02-ai-infrastructure/mcp-server-on-aks/) | AI Infrastructure | MCP server as a scalable AKS workload | MCP, Istio, KEDA | Sample added |
| [rag-pipeline-regulated](02-ai-infrastructure/rag-pipeline-regulated/) | AI Infrastructure | RAG for regulated data constraints | RAG, AI Foundry | Sample added |
| [llmops-pipeline](02-ai-infrastructure/llmops-pipeline/) | AI Infrastructure | Model/prompt versioning CI/CD | Azure DevOps/GitHub Actions | Planned |
| [workload-identity-patterns](03-security-zero-trust/workload-identity-patterns/) | Security | No static secrets in pods | Azure Workload Identity | Sample added |
| [secrets-store-csi](03-security-zero-trust/secrets-store-csi/) | Security | Key Vault integration | Secrets Store CSI Driver | Planned |
| [network-policy-lib](03-security-zero-trust/network-policy-lib/) | Security | Zero-trust network segmentation | Calico/Cilium | Sample added |
| [sc100-mappings](03-security-zero-trust/sc100-mappings/) | Security | SC-100 principles → AKS controls | SC-100 | Sample added |
| [policy-as-code](03-security-zero-trust/policy-as-code/) | Security | Governance guardrails | OPA Gatekeeper, Azure Policy | Sample added |
| [secure-rag-chatbot-e2e](examples/secure-rag-chatbot-e2e/) | End-to-End Example | Full stack combining all three pillars | Istio + KEDA + AI Foundry + Workload Identity | Planned |

## Architecture diagram

See [`04-reference-diagrams/overall-architecture.svg`](04-reference-diagrams/overall-architecture.svg) for the high-level view, and individual project folders for component-level diagrams (e.g. [`mcp-server-on-aks/architecture.svg`](02-ai-infrastructure/mcp-server-on-aks/architecture.svg), [`sc100-mappings/zero-trust-flow.svg`](03-security-zero-trust/sc100-mappings/zero-trust-flow.svg)).

## Repository structure

```
k8s-secure-ai-platform/
├── docs/                      # ADRs, threat models, architecture notes
├── 01-cloudnative-platform/   # AKS, Istio, KEDA, Hazelcast
├── 02-ai-infrastructure/      # AI Foundry, MCP, RAG, LLMOps
├── 03-security-zero-trust/    # Identity, secrets, network policy, SC-100
├── 04-reference-diagrams/     # Architecture SVGs/Mermaid diagrams
└── examples/                  # End-to-end walkthroughs
```

## Status

This repo is under active development. Folders currently contain stub READMEs describing what will be added. Follow along for updates as each project is populated.

## License

Apache-2.0 — see [LICENSE](LICENSE).
