# Authentication & RBAC Architecture

## JWT Authentication
- **Access Tokens**: Short-lived (30 minutes) JWT containing user ID, email, college ID, role, and permissions array.
- **Refresh Tokens**: Long-lived (7 days) securely stored token in `refresh_tokens` database table with hash verification.

## Role-Based Access Control (RBAC)
- Roles (`STUDENT`, `COLLEGE_ADMIN`, `FACULTY`, `SUPER_ADMIN`) map to granular permissions via `role_permissions` join table.
- Permissions include `student:chat`, `admin:upload_documents`, `admin:manage_connectors`, and `super:manage_colleges`.

## Multi-Tenant Security
- Cross-tenant data leaks are prevented at 3 levels:
  1. JWT claims declare `college_id`.
  2. Middleware validates matching college request parameters.
  3. Database ORM applies mandatory `college_id = :college_id` filter conditions on queries.
