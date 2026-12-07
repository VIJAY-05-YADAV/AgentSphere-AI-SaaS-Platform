# AgentSphere Database ER Diagram

```mermaid
erDiagram
    TENANTS ||--o{ USERS : contains
    TENANTS ||--o{ AGENTS : owns
    TENANTS ||--o{ TOOLS : configures
    TENANTS ||--o{ KNOWLEDGE_SOURCES : uploads
    TENANTS ||--o{ WORKFLOWS : owns
    TENANTS ||--o{ EXECUTIONS : runs
    TENANTS ||--o{ AUDIT_LOGS : generates
    TENANTS ||--o{ USAGE_EVENTS : records

    AGENTS ||--o{ PROMPT_VERSIONS : versions
    AGENTS ||--o{ EXECUTIONS : executes
    KNOWLEDGE_SOURCES ||--o{ DOCUMENT_CHUNKS : contains
    WORKFLOWS ||--o{ EXECUTIONS : triggers
    EXECUTIONS ||--o{ APPROVALS : requires

    TENANTS {
        uuid id PK
        varchar name
        timestamp created_at
    }
    USERS {
        uuid id PK
        uuid tenant_id FK
        varchar email
        varchar role
    }
    AGENTS {
        uuid id PK
        uuid tenant_id FK
        varchar name
        text system_prompt
    }
    PROMPT_VERSIONS {
        uuid id PK
        uuid agent_id FK
        integer version
        text prompt
    }
    TOOLS {
        uuid id PK
        uuid tenant_id FK
        varchar name
        jsonb configuration
    }
    KNOWLEDGE_SOURCES {
        uuid id PK
        uuid tenant_id FK
        varchar filename
        varchar status
    }
    DOCUMENT_CHUNKS {
        uuid id PK
        uuid source_id FK
        text content
    }
    WORKFLOWS {
        uuid id PK
        uuid tenant_id FK
        varchar name
        jsonb steps
    }
    EXECUTIONS {
        uuid id PK
        uuid tenant_id FK
        uuid agent_id FK
        varchar status
    }
    APPROVALS {
        uuid id PK
        uuid execution_id FK
        varchar status
    }
    USAGE_EVENTS {
        uuid id PK
        uuid tenant_id FK
        integer tokens
    }
    AUDIT_LOGS {
        uuid id PK
        uuid tenant_id FK
        varchar action
    }
```

Note: This is a logical relationship diagram. Verify exact column names and constraints against `db/init.sql` before treating it as the physical database schema.
