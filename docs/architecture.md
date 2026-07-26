# CampusAI System Architecture

CampusAI is an enterprise multi-tenant AI Assistant SaaS designed for higher education institutions.

```
                  +-------------------------------------------------+
                  |                  Client Apps                    |
                  +-------------------------------------------------+
                  | Landing | Student Portal | Admin | Super Admin  |
                  +--------------------+----------------------------+
                                       | HTTP / REST API (JWT)
                                       v
                  +-------------------------------------------------+
                  |               FastAPI API Gateway               |
                  |             (MultiTenantMiddleware)             |
                  +--------------------+----------------------------+
                                       |
           +---------------------------+---------------------------+
           |                           |                           |
           v                           v                           v
+---------------------+     +--------------------+     +-----------------------+
|  PostgreSQL Database|     |  ChromaDB Vector   |     | Connector Integrations|
| (Multi-Tenant Data) |     |  (Isolated Names)  |     | (ERP, LMS, Library)   |
+---------------------+     +--------------------+     +-----------------------+
```

## Key Architecture Principles
1. **Multi-Tenant Data Isolation**: Every PostgreSQL table includes `college_id` foreign key constraints and every vector search operates strictly within `campus_ai_{college_id}` ChromaDB collection namespaces.
2. **Decoupled Monorepo Structure**: React Next.js 15 apps reside under `apps/` while Python FastAPI services reside in `backend/` and shared TS assets live in `packages/`.
3. **Plug-and-Play Connectors**: Common abstract interface `BaseConnector` enables seamless addition of new institutional data sources without altering core RAG engines.
