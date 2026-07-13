# Sc100 Mappings

**Status:** Sample added — see files in this folder

Matrix mapping Microsoft SC-100 Zero Trust principles to concrete AKS controls.

## Contents

See [`zero-trust-flow.svg`](zero-trust-flow.svg) for the request-level diagram.

| SC-100 principle | AKS control in this repo |
|---|---|
| Verify explicitly | Istio `PeerAuthentication` (STRICT mTLS) + `AuthorizationPolicy` — see `01-cloudnative-platform/istio-mesh-patterns/` |
| Use least privileged access | Azure Workload Identity + Key Vault access policy scoped to specific secrets — see `workload-identity-patterns/` |
| Assume breach | Default-deny `NetworkPolicy` per namespace — see `network-policy-lib/` |
| Verify explicitly (workload identity) | No static credentials in pods; federated identity credential tied to a ServiceAccount subject |
| Least privilege (admission control) | OPA Gatekeeper `ConstraintTemplate` rejecting pods without Workload Identity label — see `policy-as-code/` |
| Assume breach (segmentation) | Istio mesh mTLS + NetworkPolicy provide defense-in-depth at both L4 and L7 |

## Related
- See the top-level [README](../../README.md) for the overall repo architecture.
