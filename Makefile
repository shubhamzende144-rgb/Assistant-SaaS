.PHONY: help dev build clean docker-up docker-down db-migrate db-revision test lint

help:
	@echo "CampusAI - Enterprise AI Assistant Platform Makefile"
	@echo "-----------------------------------------------------"
	@echo "make dev           - Start all frontend & backend services concurrently"
	@echo "make dev-backend   - Start FastAPI backend with hot-reload"
	@echo "make dev-student   - Start Next.js student portal"
	@echo "make dev-admin     - Start Next.js college admin portal"
	@echo "make dev-super     - Start Next.js super admin portal"
	@echo "make dev-landing   - Start Next.js landing website"
	@echo "make db-migrate    - Run Alembic database migrations"
	@echo "make db-revision   - Create a new Alembic migration revision"
	@echo "make docker-up     - Start all Docker services (PostgreSQL, ChromaDB, Redis, Apps)"
	@echo "make docker-down   - Stop all Docker services"
	@echo "make install       - Install dependencies for backend and all JS workspaces"

install:
	npm install
	cd backend && pip install -r requirements.txt

dev:
	npm run dev

dev-backend:
	cd backend && uvicorn main:app --reload --port 8000 --host 0.0.0.0

dev-student:
	npm run dev:student

dev-admin:
	npm run dev:admin

dev-super:
	npm run dev:super-admin

dev-landing:
	npm run dev:landing

db-migrate:
	cd backend && alembic upgrade head

db-revision:
	cd backend && alembic revision --autogenerate -m "$(m)"

docker-up:
	docker-compose up -d --build

docker-down:
	docker-compose down

lint:
	npm run lint
	cd backend && flake8 . --max-line-length=100 || true

test:
	cd backend && pytest
