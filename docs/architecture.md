# AgentSphere architecture

```mermaid
flowchart LR
  U[Browser / Next.js] -->|REST + bearer JWT| A[Express API]
  A --> P[(PostgreSQL + pgvector)]
  A --> R[(Redis)]
  A --> F[FastAPI document service]
  A --> M[Mock adapter or OpenAI]
  A --> AU[Audit + usage events]
```

## Trust boundaries

- The browser is untrusted. All authorization decisions are made in Express.
- `tenant_id` is taken from the verified JWT (or the fixed seeded tenant only when local `DEMO_MODE=true`), never from a resource request body.
- Resource list/update/delete queries include both resource ID and tenant ID.
- Uploaded documents and model output are untrusted content.
- Provider credentials are read from environment variables and are never returned by API endpoints.
- PostgreSQL is the system of record. Redis is provisioned but no asynchronous worker currently consumes jobs.

## Request lifecycle

1. Helmet, CORS, JSON body limit, request ID and rate limiting are applied.
2. Auth middleware validates JWT or local demo mode.
3. Role middleware checks mutation permissions.
4. Resource query applies tenant scope.
5. Writes produce audit records; execution writes usage events and trace metadata.
6. Approval-required executions are created in `awaiting_approval` state until a permitted reviewer decides.

## Important limitations

This implementation is an educational baseline, not a production-certified SaaS. The current quota check is a guard, not an atomic reservation under concurrent load. The document service does not persist uploaded files or create embeddings. Redis is not wired to a worker. Production deployment, secrets vault, refresh-token revocation and comprehensive E2E tests remain to be completed.
