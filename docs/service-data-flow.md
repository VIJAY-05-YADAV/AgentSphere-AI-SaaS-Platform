# AgentSphere Service and Data Flow

```mermaid
flowchart TD
    U[User / Browser] --> W[Next.js Dashboard]
    W -->|REST API + JWT| A[Express API]
    A --> AUTH[Authentication and RBAC]
    AUTH --> TENANT[Tenant Isolation]
    TENANT --> AGENT[Agent and Prompt APIs]
    TENANT --> KNOW[Knowledge APIs]
    TENANT --> WORK[Workflow APIs]
    TENANT --> EXEC[Execution and Approval APIs]

    AGENT --> DB[(PostgreSQL + pgvector)]
    KNOW --> F[FastAPI Document Service]
    F --> DB
    EXEC --> MODEL[Model Adapter]
    MODEL --> MOCK[Mock Provider]
    MODEL --> OPENAI[Optional OpenAI Provider]
    EXEC --> DB
    EXEC --> REDIS[(Redis Infrastructure)]
    EXEC --> AUDIT[Audit and Usage Records]
    AUDIT --> DB
```

## Request lifecycle

1. User accesses the Next.js dashboard.
2. Dashboard sends requests to the Express API.
3. Authentication and authorization middleware validate requests.
4. Tenant-scoped APIs access the PostgreSQL database.
5. Document requests can be processed by the FastAPI service.
6. Agent execution uses the configured model adapter.
7. Execution, usage and audit information are persisted where implemented.

## Infrastructure notes

- PostgreSQL is the primary data store.
- Redis is provisioned; a production background worker is not implemented.
- The default model adapter is mock.
- OpenAI support is optional and requires configuration.
- Production vector embeddings and retrieval are not yet implemented.
