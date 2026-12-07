# AgentSphere Incident Runbook

| Scenario | Detection | Containment | Regression prevention |
|---|---|---|---|
| Provider outage | provider health failures, timeout rate | route to mock/fallback adapter; bounded retries | adapter contract tests and circuit breaker |
| Runaway agent loop | max-step/time budget exceeded | cancel execution; stop tool dispatch | hard max steps, timeout and idempotency key |
| Cross-tenant retrieval | tenant ID mismatch in retrieval trace | disable affected retrieval route; inspect audit | tenant-scoped integration tests and DB constraints |
| Token-cost spike | usage event exceeds quota | reject new execution; notify owner | atomic quota reservation and spend ceiling |
| Unauthorized tool call | tool scope/role check fails | deny call; audit event | allowlist tests and least-privilege scopes |

For each incident capture request ID, tenant ID, timestamps, trace, impact, root cause, fix, regression test and prevention owner. Never log API keys or raw secrets.
