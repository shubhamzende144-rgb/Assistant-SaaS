# Database Schema Design

## Database Strategy
- **Relational Data**: Stored in PostgreSQL via SQLAlchemy ORM.
- **Vector Embeddings**: Stored exclusively inside ChromaDB (NOT inside PostgreSQL).

## Schema Tables (20 Models)
1. `colleges`: Multi-tenant institution records.
2. `admins`: College administrator credentials & profile.
3. `students`: Enrolled student identity & department metadata.
4. `roles`: Role declarations per college tenant.
5. `permissions`: Granular permission capabilities.
6. `documents`: Master uploaded file metadata.
7. `document_chunks`: Extracted document text chunks linked to ChromaDB `vector_id`.
8. `website_pages`: Crawled university web pages.
9. `chat_history`: Historical Q&A messages and citation references.
10. `notifications`: Institutional & system alert records.
11. `connections`: Linked student ERP, Library, LMS accounts.
12. `api_keys`: Integration keys for external webhook access.
13. `connector_logs`: Sync execution logs for connectors.
14. `crawl_jobs`: Scraper batch execution jobs.
15. `uploads`: Raw file upload tracker.
16. `settings`: Institutional branding & RAG collection configuration.
17. `subscriptions`: SaaS billing tiers (Starter, Professional, Enterprise).
18. `audit_logs`: Audit trail for admin actions.
19. `sessions`: Active browser user sessions.
20. `refresh_tokens`: Token refresh hashes and revocation status.
