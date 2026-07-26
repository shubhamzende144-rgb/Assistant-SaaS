# Backend Request & Processing Flow

## API Request Lifecycle
1. **Inbound HTTP Request**: Client sends REST request to `/api/v1/*` with standard authorization headers and `X-College-ID`.
2. **Tenant Scoping**: `MultiTenantMiddleware` validates tenant identity and sets `request.state.college_id`.
3. **Authentication & RBAC**: Endpoint security dependency validates JWT signature and verifies requested permission against role matrix (`STUDENT`, `COLLEGE_ADMIN`, `SUPER_ADMIN`).
4. **Service Dispatch**: FastAPI router delegates business operations to domain services (`auth`, `documents`, `chat`, `connectors`).
5. **Database / Vector Access**: SQLAlchemy manages transactional reads/writes while ChromaDB client executes semantic retrieval scoped to the college namespace.
