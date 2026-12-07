# AgentSphere
## Multi-Tenant AI Agent, Knowledge and Workflow Automation Platform

**Project Type:** Educational Capstone Project  
**Repository:** https://github.com/VIJAY-05-YADAV/AgentSphere-AI-SaaS-Platform  
**Submission Date:** December 2026

## 1. Executive Summary

AgentSphere is an educational AI SaaS platform demonstrating a multi-tenant architecture for AI agent management, prompt versioning, knowledge ingestion, workflow resources, execution tracking, approvals and usage monitoring.

The system combines a Next.js frontend, Express and TypeScript API, PostgreSQL with pgvector support, Redis infrastructure and a Python FastAPI document service.

The implementation is an educational baseline and must not be represented as a production-certified platform.

## 2. Technology Stack

- Frontend: Next.js, React, TypeScript and CSS.
- Backend: Node.js, Express and TypeScript.
- Document service: Python and FastAPI.
- Database: PostgreSQL with pgvector extension support.
- Infrastructure: Docker Compose.
- Cache infrastructure: Redis.
- Testing: API tests and Python pytest suite.
- CI: GitHub Actions.

## 3. Core Implemented Capabilities

- Dashboard and workspace interface.
- Tenant-aware authentication and resource APIs.
- Agent and prompt version endpoints.
- Tool and knowledge resource endpoints.
- Workflow resource endpoints.
- Agent execution and execution history.
- Human approval states.
- Usage and audit records.
- Document validation and text chunking.
- OpenAPI schema endpoint.
- Docker-based local development environment.

## 4. Architecture

The browser communicates with the Express API. The API applies authentication, authorization and tenant-scoped resource access before interacting with PostgreSQL.

The FastAPI service provides document ingestion and analytics functionality. Agent execution uses a model adapter that supports a deterministic mock mode and optional OpenAI Chat Completions configuration.

Redis is provisioned in Docker Compose but a production queue worker is not implemented.

See:
- `docs/architecture.md`
- `docs/er-diagram.md`
- `docs/service-data-flow.md`

## 5. Security Design

The implementation includes JWT authentication, role-based checks, tenant-scoped resource queries, Helmet, CORS configuration, request validation and rate limiting.

The browser is treated as an untrusted client. Tenant identity should come from verified authentication context rather than arbitrary resource request fields.

The local demo mode is intended only for classroom demonstrations. It must be disabled in shared or hosted environments.

Production-grade secret vault integration, token revocation, comprehensive adversarial security testing and independent security review remain outstanding.

## 6. Document Processing

The Python service supports validation and ingestion of UTF-8 TXT, Markdown, CSV and JSON files within the configured size limit.

It also provides text chunking and basic analytics.

OCR, malware scanning, durable object storage, embedding generation and production vector retrieval are not implemented.

## 7. Model Gateway and Agent Execution

The default model adapter is deterministic mock mode. An optional OpenAI Chat Completions adapter can be configured using environment variables.

The implementation includes execution records, trace metadata, usage tracking and approval states.

Anthropic integration, provider failover, circuit breakers, a production multi-step worker and comprehensive cancellation controls remain future work.

## 8. Testing and Continuous Integration

The repository includes API and Python test suites and a GitHub Actions workflow.

The previously verified CI run completed successfully for the API and analytics jobs.

A successful CI run does not prove all 15 assessment requirements are complete. Additional database integration, browser E2E, tenant isolation, adversarial and load tests are still required.

## 9. Assessment Coverage

The project documentation maps the implementation and remaining evidence to all 15 assessment areas.

The current implementation is partial in several advanced areas, including production orchestration, provider integrations, vector retrieval, deployment automation, fault injection and monitoring.

Refer to `docs/assessment-matrix.md` for the detailed status.

## 10. Known Limitations

- Dashboard panels may contain illustrative sample metrics.
- Default model execution uses a mock provider.
- OpenAI integration requires a valid API key and configuration.
- Production-grade embeddings and retrieval are not implemented.
- Redis is provisioned but no production queue worker is connected.
- External tool execution and payment integrations are not implemented.
- Production hosting, custom domain, HTTPS, backup/restore verification and monitoring are not demonstrated.
- Automated end-to-end and fault-injection coverage is incomplete.

## 11. Running the Project

Requirements: Docker Desktop.

From the project directory:

```powershell
docker compose up --build -d
docker compose ps
```

Open:
- Dashboard: http://localhost:3000
- API health: http://localhost:4000/health
- OpenAPI JSON: http://localhost:4000/api/openapi.json
- FastAPI docs: http://localhost:8000/docs

Use `.env.example` as the configuration template. Never commit `.env` or real secrets.

## 12. Conclusion

AgentSphere demonstrates an educational foundation for a multi-tenant AI SaaS application, including frontend, backend APIs, database infrastructure, document processing, execution records, approvals and CI testing.

The project provides a foundation for further development. Production readiness and complete satisfaction of every assessment requirement would require the additional work and evidence documented in the assessment matrix.

## 13. Repository

https://github.com/VIJAY-05-YADAV/AgentSphere-AI-SaaS-Platform
