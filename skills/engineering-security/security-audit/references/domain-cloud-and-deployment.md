# Domain: cloud and deployment targets

Last verified 2026-12-02. Condensed from the MIT-licensed Cloudflare security-audit skill (CLOUD-AND-DEPLOYMENT.md); attribution in [sources.md](sources.md). Companion to [attack-classes-catalog.md](attack-classes-catalog.md). The cheap read of infrastructure files is [cloud-infrastructure-checklist.md](cloud-infrastructure-checklist.md); the candidate gate and verdict states are in [full-audit-protocol.md](full-audit-protocol.md).

#### When to read this file

The repository defines cloud identity, infrastructure, containers, Kubernetes, service mesh, serverless functions, edge workers, ingress, object storage, managed services or environment-specific configuration. The question is whether deployed components get the intended identity, isolation, network reachability, secrets and policy. Source often states intent, not live fact, so separate source-confirmed defects from deployment-validation needs. Use [domain-supply-chain-and-release.md](domain-supply-chain-and-release.md) for build and promotion trust, [domain-web-protocol-and-auth.md](domain-web-protocol-and-auth.md) for HTTP proxy semantics and [domain-data-isolation-and-lifecycle.md](domain-data-isolation-and-lifecycle.md) for data-store tenant scope.

## Core discipline (put in every agent prompt for this domain)

- Do not infer a live exposure from a manifest alone: establish which environment consumes it, which defaults or overlays modify it and whether the source path is active.
- Map each workload identity to specific operations and resources. Broad policy is a finding only when lower-trust input can reach an unauthorized action.
- Ingress, proxies, mesh, metadata services and admission policy are real boundaries, but count a control only when its configuration and attachment are visible.
- A secret reference is not secret disclosure; require a lower-trust reader, output, artifact, log path or unsafe fallback.
- `confirmed` for active in-repo configuration and local rendering or policy validation; `needs_validation` for account policy, network attachment, runtime admission, hosted metadata or drift that needs owner observation.

## Workload identity and IAM classes

**Workload identity overreach**
A workload, pod, function, edge worker or node identity can act on tenants, accounts, resources or APIs beyond its role, and untrusted request or job input selects the target. Review policy conditions, resource patterns, service-account attachment, namespace mapping and fallback credentials.

**Cross-account or cross-tenant role confusion**
Role assumption, external ids, token exchange, workload federation or resource policies accept identity claims not bound to the intended source account, audience, repository, namespace or workload. Establish both the trust policy and the caller-controlled claim.

**Application authorization delegated to cloud metadata**
An app trusts caller-supplied identity headers, tags, labels, account ids or resource metadata without verifying they came from the cloud control plane or a trusted proxy. Cloud IAM and application authorization are separate checks.

## Ingress, network and control-plane classes

**Unexpected service or management-plane reachability**
An ingress, service, listener, security group, load-balancer annotation, port mapping or bind exposes an admin, debug, metrics, node, control-plane or internal API to a lower-trust network. Missing network controls alone are `needs_validation`; a repository-controlled public route to a sensitive handler can be `confirmed`.

**Trusted-proxy and mesh identity bypass**
A backend accepts forwarded identity, mTLS subject or authorization metadata from peers outside the intended ingress or sidecar, or an alternate port or a health or legacy path bypasses the mesh. Verify header stripping, peer reachability and fail-open behavior when the proxy is absent.

**Metadata and internal-service reachability**
An untrusted URL, destination or protocol selection reaches instance or container metadata, control-plane sockets or internal APIs with workload credentials. URL parsing and redirects belong to the ordinary Resource and file handling class; here establish the deployed network, metadata-version and identity boundaries.

## Container and orchestration classes

**Host or control-plane capability exposure**
A lower-trust workload can select privileged mode, capabilities, host namespaces, host paths, device mounts, runtime sockets or service-account tokens that cross into node or control-plane authority. A bare missing seccomp profile or read-only filesystem is hardening unless a reachable operation crosses that boundary.

**Admission and policy path inconsistency**
One deployment route enforces image identity, namespace, resource, secret or privilege policy while another controller, job, upgrade, restore or compatibility path does not. Confirm the alternate route and the resulting deployed object.

**Namespace and label trust confusion**
Network, admission, secret or workload-identity policy relies on labels, annotations, names or namespaces a less-trusted principal can set. Compare who controls selectors with what authority matching grants.

## Configuration and secret lifecycle classes

**Security-control precedence drift**
Development values, chart defaults, environment variables, flags, feature gates, sidecar injection or per-region overlays disable authentication, transport security, tenant scoping or audit policy in a deployed environment. Render the final configuration for each maintained deployment, not just the base file.

**Secret exposure across workload boundaries**
Secrets in logs, crash reports, process arguments, shared environment, broad volumes, build outputs, service discovery or read APIs reachable by another workload or tenant. Check the secret type and authority; a public endpoint or key id is not a credential.

**Credential renewal and outage fallback**
Failure to mount, refresh, rotate or revoke a workload credential leaves stale credentials active or makes an app accept a less trusted identity mode. Review startup, readiness, reconnect and cached-client behavior.

## Managed storage, events and edge classes

**Object and signed-URL policy confusion**
Bucket or container policy, object keys, CDN origins or signed URLs fail to bind principal, operation, object namespace, audience or expiry. Review list and version operations and write paths as well as reads.

**Event-source identity confusion**
A function or worker trusts event body fields as source identity without validating the provider-signed envelope, subscription or topic, account, region and replay state. Compare push, pull, retry and dead-letter paths.

**Edge/runtime boundary mismatch**
An edge or serverless runtime assumes a secret, API, filesystem, isolation or tenant policy that differs from the origin runtime, and fallback to origin changes authority or cache behavior. Confirm which configuration selects each path.

## Universal moves

- Render every maintained environment and build a matrix of external port, workload identity, network peers, mounted secrets and cloud resources; differences need an owner or policy explanation.
- Follow a lower-trust request, object, label or event into cloud policy: which workload credential performs the final operation, and what condition should scope it.
- Diff normal deploy, migration, restore, node maintenance, failover and local or emulator paths; review behavior when the mesh, admission, identity, secret or policy service is unavailable.

## Validation rules (before reporting any finding here)

1. Establish the active source path and effective deployment object; otherwise `needs_validation`, naming the rendered manifest or owner-observed attachment that is missing.
2. Name the lower-trust caller or workload, the cloud or application identity, the controllable selector, the affected resource and the unauthorized operation or disclosure.
3. Verify provider and orchestrator defaults at the pinned version; assume no public IP, reachable metadata service, permissive firewall or absent admission attachment.
4. Local validation may render templates, evaluate policy, inspect container or user namespaces in an isolated fixture, or run an emulator with dummy identities; never probe live endpoints or alter shared cloud resources.
5. `confirmed` only with a complete active source trace and a concrete boundary result; `needs_validation` with the exact deployed policy, identity attachment, overlay, network or drift observation needed.
