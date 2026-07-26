# Coding Standards & Guidelines

## General Rules
- Maintain strict multi-tenant scoping (`college_id`) on all database queries and vector operations.
- Avoid writing business logic or hardcoding credentials inside components or handlers.

## Python (FastAPI Backend)
- Type annotations required on all function signatures.
- Flake8 compliance (max line length 100).
- Pydantic models for request validation and response schemas.

## TypeScript (Next.js & Shared Packages)
- Strict mode enabled (`"strict": true`).
- Export type definitions from `@campus-ai/types`.
- Use React Query for all server data fetching.
