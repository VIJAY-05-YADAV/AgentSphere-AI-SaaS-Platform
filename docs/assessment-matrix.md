# Assessment evidence matrix

This matrix maps the 15 assessment areas to implementation and evidence. It deliberately distinguishes implemented functionality from planned or simulated features.

| # | Area | Implemented evidence | Gaps / evidence still required |
|---:|---|---|---|
| 01 | AI SaaS frontend | `apps/web/app/page.tsx`, responsive CSS, workspace navigation and CRUD modals | Replace remaining sample dashboard metrics with live API data; add Playwright screenshots and E2E suite |
| 02 | Platform backend | `apps/api/src/index.ts`, auth, CRUD, executions, approvals, usage | DB-backed integration tests and complete route validation |
| 03 | Data architecture | `db/init.sql`, tenant-scoped entities and indexes | ER diagram, migration tool and tested migration chain |
| 04 | Platform security | JWT, RBAC, tenant query scoping, Helmet, CORS, rate limiting | Disable demo mode for hosted use; token revocation, security review, automated isolation tests |
| 05 | Document pipeline | FastAPI upload validation, UTF-8 extraction and chunking | OCR, antivirus scanning, durable storage, retry/reprocessing |
| 06 | Model gateway | Mock adapter and optional OpenAI Chat Completions branch | Anthropic, provider failover, circuit breaker, provider contract tests |
| 07 | Orchestration | Execution persistence, idempotency key, trace metadata, approval pause | Multi-step workflow worker, cancellation, max-step/time budget |
| 08 | Provider integrations | OpenAI API option | External tool runtime, Anthropic, email/CRM and payment integrations |
| 09 | AI infrastructure | Compose services for API, web, PostgreSQL/pgvector, Redis, FastAPI | Redis worker and production observability |
| 10 | Prompt governance | Versioned prompt endpoints | Prompt diff, rollback, approval/release policy and immutable audit |
| 11 | CI/CD | GitHub Actions Node/Python build and test jobs | Deployment pipeline, coverage thresholds and release promotion |
| 12 | Safety/reliability | Zod validation, rate limit, tenant checks, approval and quota guard | Concurrency-safe quota reservation, adversarial evals, load tests |
| 13 | API documentation | OpenAPI JSON endpoint, Postman collection, README | Complete every schema/response and generated client |
| 14 | Deployment | Local Docker Compose baseline | Public app URL, domain/HTTPS, backups, restore drill and monitoring |
| 15 | Incident simulation | Incident center and `incident-runbook.md` | Automated fault injection, evidence logs and regression suite |

## Evidence to capture for final submission

1. `docker compose ps` showing healthy services.
2. Browser screenshots for overview, agent create, workflow create, knowledge create, execution and approval.
3. `/health`, `/api/openapi.json`, `/docs` outputs.
4. API and Python test logs.
5. GitHub Actions successful run.
6. Tenant isolation tests using two separately registered tenants.
7. Deployment URL and HTTPS only if a real hosted deployment is completed.
