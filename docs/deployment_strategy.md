# Deployment & Container Strategy

## Development Environment
- `docker-compose.yml` runs PostgreSQL (5432), ChromaDB (8001), Redis (6379), and FastAPI Backend (8000).

## Production Strategy
- **Container Registry**: Multi-stage Docker build for FastAPI and Next.js static output.
- **Storage Layer**: Seamless migration from local storage (`/storage/`) to AWS S3 or MinIO bucket (`STORAGE_TYPE=s3`).
- **Database Scaling**: Managed PostgreSQL instance (AWS RDS / GCP Cloud SQL) with read replicas.
- **Vector DB Scaling**: Dedicated ChromaDB cluster or Pinecone/Weaviate integration ready.
