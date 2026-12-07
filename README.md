# AgentSphere — Multi-Tenant AI Agent, Knowledge & Workflow Automation Platform

AgentSphere is an educational capstone implementation of a multi-tenant AI operations platform. It includes a Next.js dashboard, Express/TypeScript API, PostgreSQL + pgvector schema, Redis infrastructure, and a FastAPI document/analytics service.

> **Honest implementation status:** the dashboard is a working assessment UI, but some panels still contain illustrative sample metrics. The default model adapter is a deterministic mock. OpenAI chat-completions support is available when `MODEL_PROVIDER=openai` and `OPENAI_API_KEY` are configured. Anthropic, production-grade vector retrieval/embeddings, external tool execution, payment processing, background workers, and production hosting are not implemented. Do not describe those as completed integrations.

## Services

| Service | Local URL | Purpose |
|---|---|---|
| Next.js dashboard | http://localhost:3000 | Workspace UI |
| Express API | http://localhost:4000 | Auth, tenant resources, execution, approvals, usage |
| API health | http://localhost:4000/health | Database connectivity |
| OpenAPI JSON | http://localhost:4000/api/openapi.json | API schema |
| API docs landing | http://localhost:4000/api/docs | API documentation entry |
| FastAPI docs | http://localhost:8000/docs | Document and analytics service |
| PostgreSQL | localhost:5432 | System of record |
| Redis | localhost:6379 | Provisioned cache/queue infrastructure (worker not implemented) |

## Quick start (Docker Desktop)

1. Install Docker Desktop and start it.
2. Copy `.env.example` to `.env`.
3. Change `POSTGRES_PASSWORD`, `JWT_SECRET`, and `JWT_REFRESH_SECRET`. Use long random secrets.
4. For a local classroom demo only, `DEMO_MODE=true` enables access to the seeded `Acme AI Studio` tenant without a login screen. Set `DEMO_MODE=false` in shared, hosted, or production environments. With demo mode off, API requests need a bearer token.
5. Run PowerShell or terminal in this project directory:
   ```powershell
   docker compose up --build -d
   docker compose ps
   ```
6. Open the dashboard at http://localhost:3000.
7. Verify:
   ```powershell
   Invoke-RestMethod http://localhost:4000/health
   Invoke-RestMethod http://localhost:4000/api/openapi.json
   Invoke-RestMethod http://localhost:8000/health
   ```

To stop:
```powershell
docker compose down
```

To reset the local database **and delete its persisted data**:
```powershell
docker compose down -v
docker compose up --build -d
```
Only do this when you are comfortable deleting local assessment records. `db/init.sql` runs automatically only when the PostgreSQL data volume is first created; existing volumes need a migration or a deliberate reset.

## Local development

Requirements: Node.js 20+, npm, Python 3.12+, PostgreSQL with pgvector, Redis.

```bash
npm install
npm run dev
```

Run the Python service separately:
```bash
cd services/analytics
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Authentication

- `POST /api/auth/register` creates a tenant and its first owner account.
- `POST /api/auth/login` returns a short-lived access token and refresh token.
- `POST /api/auth/refresh` issues a new access token.
- `GET /api/me` returns the authenticated identity.
- For authenticated requests, send `Authorization: Bearer <accessToken>`.
- Local demo mode bypasses authentication and maps requests to the seeded demo tenant. It is **not** an acceptable production security setting.

Example registration:
```json
{"name":"Demo Owner","email":"owner@example.test","password":"A-Long-Unique-Password-2026"}
```

## API overview

- Auth: `/api/auth/register`, `/api/auth/login`, `/api/auth/refresh`, `/api/me`
- Tenant resources: `/api/agents`, `/api/tools`, `/api/knowledge`, `/api/workflows` (GET/POST/PATCH/DELETE)
- Prompt versioning: `/api/agents/:id/prompts` (GET/POST)
- Execution: `/api/execute`, `/api/executions`
- Human approval: `/api/approvals`, `/api/approvals/:id`
- Usage and governance: `/api/dashboard`, `/api/usage`, `/api/audit-logs`, `/api/tenant`
- API schema: `/api/openapi.json`

Resource writes are tenant-scoped. JSONB payloads for workflow `steps` and knowledge `chunks` are serialized before storage. Agent execution supports idempotency keys, a monthly token quota guard, persisted usage events, audit records, and approval pause/decision states.

## AI provider configuration

Default:
```env
MODEL_PROVIDER=mock
```
The mock adapter is deliberately labeled and does not call a model.

OpenAI:
```env
MODEL_PROVIDER=openai
OPENAI_API_KEY=your_key_here
```
The API sends the configured agent model (or `gpt-4o-mini` for the default agent) and system prompt to OpenAI Chat Completions. Provider errors return a safe error response; secrets are not returned in API responses. Monitor usage and costs before enabling a paid provider. Never commit `.env`.

## Python document/analytics service

- `POST /documents/chunk` validates and chunks text.
- `POST /documents/ingest` accepts UTF-8 TXT, MD, CSV, and JSON files up to 10 MB.
- `POST /analytics/summary` returns word/character counts and frequent terms.
- This service returns extracted/chunked content; production OCR, malware scanning, embeddings, pgvector indexing, and retrieval are follow-on work.

## Tests and build

```bash
npm run build
npm run test -w apps/api
cd services/analytics
pip install -r requirements.txt
pytest -q
```

GitHub Actions runs API TypeScript build/API tests and Python service tests.

## Assessment coverage and limitations

| Assessment | Current implementation | Status / remaining evidence |
|---|---|---|
| 01 Frontend | Responsive Next.js dashboard, navigation, resource panels, charts and modals | UI includes illustrative seed metrics; replace with fully live metrics and add browser E2E tests |
| 02 Backend | Express REST API, resource CRUD, auth, execution, approvals, usage | Add integration tests against a disposable PostgreSQL instance |
| 03 Data architecture | PostgreSQL schema, tenant IDs, indexes, JSONB, pgvector extension | Add formal ERD and tested migration history |
| 04 Security | JWT, role checks, tenant-scoped CRUD, rate limit, Helmet, CORS | Demo bypass must be disabled outside local demo; add refresh-token revocation, key vault, security review |
| 05 Document pipeline | FastAPI text ingestion, validation and chunking | OCR, AV scanning, durable object storage and reprocessing queue not implemented |
| 06 Model gateway | Mock adapter and optional OpenAI adapter | Anthropic adapter, provider failover/circuit breaker and provider contract suite not implemented |
| 07 Orchestration | Persisted executions, trace metadata, idempotency, approval state | Multi-step worker orchestration and cancellation/time-budget enforcement not implemented |
| 08 Provider integrations | OpenAI Chat Completions option | No Anthropic, payment, email, CRM or external tool runtime integration |
| 09 Infrastructure | Compose: web, API, PostgreSQL/pgvector, Redis, FastAPI | Redis is provisioned but no queue worker is wired |
| 10 Prompt governance | Prompt version API with incrementing versions | Prompt diff, rollback, signed release and approval workflow need completion |
| 11 CI/CD | GitHub Actions API and Python test jobs | Deployment pipeline, coverage gates and environment promotion not configured |
| 12 Safety/reliability | Input validation, tenant checks, idempotency, approval and quota guard | Add concurrency-safe quota reservation, adversarial evals and load testing |
| 13 API docs | OpenAPI JSON endpoint, Postman collection | Expand schema coverage and add generated client examples |
| 14 Deployment | Docker Compose local deployment baseline | No public deployment URL, custom domain, HTTPS, backup/restore proof or production monitoring |
| 15 Incident simulation | Incident center UI and incident runbook | Scenarios are guided exercises, not automated fault-injection tests |

## Submission evidence checklist

- [ ] GitHub repository URL and commit history
- [ ] Screenshots or recording of dashboard, CRUD, execution, approval and tenant isolation
- [ ] API health, OpenAPI JSON, Postman collection and sample requests
- [ ] Passing API and Python test output
- [ ] Docker Compose service status and logs
- [ ] CI run URL
- [ ] If deployment is required: public URL, HTTPS, deployment logs, backup/restore evidence
- [ ] Known limitations and mock integrations disclosed in the report

## Safety and data handling

Use synthetic assessment data only. Never upload patient records, personal data, payment credentials, or production secrets. Treat model output and uploaded documents as untrusted. This is an educational project and is not security-certified or production-ready.
