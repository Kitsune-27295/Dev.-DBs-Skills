# Handing off a step that commits spend

Applies to compute quotes and bookings, paid serving or training jobs, and any similar purchase. Vendor verbs change and some advertised capabilities are not built: check the installed tool's current help and docs.

## Quote and accept

1. Install the vendor client, with the user's approval, from its canonical, pinned source; point to it by explicit path, not a name lookup, since it carries credentials.
2. Collect every hard constraint from the buyer (hardware, count and per-node topology, duration, ceiling rate, region, interconnect, start window, contract type, partial fill). Check arithmetic; do not derive what they did not say; "any" only if they say so.
3. Submit a request for quote only with authority to do so. Inventory prices are indicative; a rate is fixed only when a firm quote says so.
4. Accept only on explicit approval of that quote, and say what acceptance does (human desk review, reservation or charge).
5. After a transport failure, check status before resubmitting.
6. Revoke device credentials only when asked; if remote revocation fails, do not delete the local copy as a substitute.

Qualification tests that touch nodes need authority over the named nodes and run only what was specified.

## Workloads on booked capacity (serving, training)

Before creating anything, require all of:

- server-verified, unexpired entitlement for that account, hardware and term (memory, a quote or SSH access prove nothing);
- an immutable reviewed manifest (model and revision, data provenance, engine, exposure, storage, runtime and cost ceilings) with a digest; hash the bytes of the opened regular file, reject symlinks;
- a single-use confirmation bound to account, action, digest and cost, expiring;
- an idempotency key, so a lost response is resolved by querying, not by creating again;
- status, logs, cancel and cleanup operations. Cleanup never releases the underlying booking unless separately authorized.

Report "ready" only after health, model identity and a canary pass. If the platform offers no such operation, stop and say so.
