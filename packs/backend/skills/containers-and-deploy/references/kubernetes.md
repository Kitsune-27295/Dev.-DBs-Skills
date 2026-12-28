# Kubernetes

API versions and defaults as of 2026-12; check the docs of the cluster's version.

## Probes

| Probe | Failure does | Rule |
|---|---|---|
| startup | restarts the container | use for slow boots; `failureThreshold x periodSeconds` covers the worst start |
| liveness | restarts the container | checks only this process; never a database or another service, or one outage restarts everything |
| readiness | removes the Pod from Service endpoints | may check what this Pod needs to serve |

A startup probe replaces guessing `initialDelaySeconds`. Without a liveness need, omit liveness.

## Shutdown

Endpoint removal and `SIGTERM` happen in parallel, so requests can still arrive for a few seconds. Drain on
`SIGTERM`, or add a short `preStop` sleep, which counts against `terminationGracePeriodSeconds` (default 30).

## Resources

- The scheduler places by requests. Exceeding a memory limit kills the container (`OOMKilled`, exit 137); exceeding a
  CPU limit throttles it, which looks like latency.
- Limits without requests make requests equal the limits.
- Utilization-based autoscaling is computed against requests, so it needs them. Do not scale on memory when the runtime
  never gives memory back.
- A `PodDisruptionBudget` with `minAvailable` equal to the replica count blocks every node drain.

## Security

```yaml
securityContext:            # per container
  runAsNonRoot: true
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true   # add an emptyDir for /tmp
  capabilities: {drop: [ALL]}
  seccompProfile: {type: RuntimeDefault}
```

- `runAsNonRoot` needs a numeric user in the image or `runAsUser`.
- Set `automountServiceAccountToken: false` unless the app calls the API; then bind a namespaced `Role` to its own
  ServiceAccount, never `cluster-admin`.
- A `Secret` is base64, unencrypted in etcd unless encryption at rest is configured. `list` on secrets reveals their
  contents, and permission to create Pods in a namespace is effectively permission to read its secrets.
- Do not commit Secret manifests with values; use the team's sealed or external secret tool.

## Ingress

Ingress NGINX (the community controller) was retired in March 2026: no further releases or security fixes. Do not
start new work on it; use Gateway API or a maintained controller, and note that its annotations do not carry over.

## Jobs

`restartPolicy` must be `OnFailure` or `Never`; set `backoffLimit` and `activeDeadlineSeconds`. A `CronJob` can start a
run twice or skip one, so make the work idempotent; `concurrencyPolicy: Forbid` stops overlap.

## Diagnosing

```bash
kubectl config current-context                    # first, every time
kubectl describe pod NAME -n NS                   # events: image pull, scheduling, probe failures
kubectl logs NAME -n NS --previous                # the crashed container
kubectl get events -n NS --sort-by=.lastTimestamp
kubectl diff -f manifests/                        # before apply
kubectl rollout status deployment/NAME -n NS --timeout=120s
kubectl rollout undo deployment/NAME -n NS        # changes live state: authorize
```

- `Pending`: not schedulable (requests, taints, selectors, unbound volume). `CrashLoopBackOff`: read the previous logs
  and the exit code. `ImagePullBackOff`: name, tag or pull secret.
- `rollout undo` restores the Pod template only, not ConfigMaps, Secrets or the database.
- Changing a ConfigMap or Secret does not restart Pods; environment variables keep the old value until they restart.
