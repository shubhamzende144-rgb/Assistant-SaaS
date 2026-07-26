# Frontend Application Flow

## Applications & Target Users
1. **Landing App (`apps/landing`)**: Port 3000 - Public marketing, feature showcases, pricing tiers, and login routing.
2. **Student Portal (`apps/student`)**: Port 3001 - Student portal containing RAG chat, timetable, attendance, library books, and connection links.
3. **College Admin Portal (`apps/admin`)**: Port 3002 - Institutional panel for uploading handbooks, monitoring crawlers, managing students/faculty, and configuring connectors.
4. **Super Admin Portal (`apps/super-admin`)**: Port 3003 - Global SaaS management for provisioning college tenants, tracking MRR, storage, and AI token usage.

## State Management & Shared Packages
- **React Query (`@tanstack/react-query`)**: Handles server state, caching, auto-refetching, and pagination.
- **Zustand**: Manages local UI state (chat sessions, active filters, sidebar toggles).
- **`packages/ui`**: Standardized shadcn/ui components ensuring visual consistency across all 4 web apps.
- **`packages/sdk`**: Strongly typed fetch client used by all frontend applications.
