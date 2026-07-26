<<<<<<< HEAD
# Assistant-SaaS
# AI Campus Assistant SaaS - Project Bootstrap

You are a senior software architect and full-stack engineer.

I want to build a production-ready SaaS platform called **CampusAI**.

The goal is to provide every college with its own AI assistant that can answer questions from students using RAG and securely access the student's own connected accounts (ERP, library, email, LMS).

This is NOT a simple chatbot.

It is a multi-tenant SaaS where each college has isolated data.

Do NOT generate the full application in one step.

Your first task is ONLY to create the complete project architecture, folders, configuration, database schema, and starter files.

Everything must be modular and scalable.

---

# Tech Stack

Frontend

* Next.js 15 (App Router)
* TypeScript
* Tailwind CSS
* shadcn/ui
* React Query
* Zustand

Backend

* FastAPI
* Python
* SQLAlchemy
* Alembic
* JWT Authentication

Database

* PostgreSQL

Vector Database

* ChromaDB

Storage

* Local storage (development)
* Easy migration to S3/MinIO later

AI

* LangChain
* ChromaDB
* Sentence Transformers
* OpenAI-compatible interface (replaceable with Ollama later)

Deployment

* Docker
* Docker Compose

---

# Architecture

Create a monorepo.

campus-ai/

apps/

* landing
* student
* admin
* super-admin

backend/

packages/

* ui
* types
* auth
* sdk

database/

docker/

docs/

scripts/

---

# Applications

## Landing Website

Purpose

Marketing website.

Pages

* Home
* Features
* Pricing
* About
* Contact
* Login

---

## Student Portal

Pages

Dashboard

Chat

Connections

Profile

Notifications

Library

Timetable

Attendance

Settings

---

## College Admin Portal

Pages

Dashboard

Students

Documents

Website Sync

Knowledge Base

Uploads

Analytics

Departments

Faculty

Settings

API Keys

Connectors

Users

Roles

Logs

---

## Super Admin Portal

Pages

Dashboard

Colleges

Subscriptions

Users

Storage

Billing

Support

AI Usage

System Logs

Monitoring

---

# Backend Modules

backend/

auth/

users/

students/

admins/

colleges/

documents/

uploads/

crawler/

rag/

embeddings/

vectordb/

chat/

llm/

erp/

library/

email/

lms/

analytics/

notifications/

roles/

permissions/

storage/

utils/

middleware/

config/

---

# Connectors

Create a connector architecture.

Every connector should implement the same interface.

Website Connector

ERP Connector

Library Connector

Email Connector

LMS Connector

Document Connector

Future connectors should be easy to add.

---

# Database Schema

Create SQLAlchemy models and Alembic migrations.

Tables

colleges

admins

students

roles

permissions

documents

document_chunks

website_pages

chat_history

notifications

connections

api_keys

connector_logs

crawl_jobs

uploads

settings

subscriptions

audit_logs

sessions

refresh_tokens

Do NOT create vectors inside PostgreSQL.

Vectors belong inside ChromaDB.

---

# Multi-Tenant Design

Every college has its own isolated workspace.

Every table should contain a college_id where appropriate.

Students must never access another college's data.

---

# Authentication

Student Login

Admin Login

Super Admin Login

JWT

Refresh Tokens

RBAC

OAuth-ready architecture

---

# Student Connections

Create placeholder modules for

ERP Connection

Library Connection

College Email

LMS

Google Drive

Microsoft 365

Only architecture.

No implementation yet.

---

# RAG Pipeline

Create folders for

Crawler

Document Parser

Chunking

Embeddings

Retriever

Prompt Templates

Citation Engine

Re-ranking

Only architecture.

---

# Document Support

Prepare parsers for

PDF

DOCX

XLSX

CSV

TXT

PPTX

HTML

Markdown

---

# Storage Structure

storage/

documents/

images/

logos/

uploads/

temp/

exports/

---

# API Structure

/api/v1/

auth

students

admins

colleges

documents

uploads

chat

connections

erp

library

email

crawler

analytics

notifications

settings

---

# Frontend Components

Create folders for

Layout

Navbar

Sidebar

Chat

Message

Input

Tables

Cards

Charts

Forms

Dialogs

Uploads

Settings

Notifications

Authentication

---

# Environment Files

Create

.env.example

docker-compose.yml

Dockerfile

README.md

requirements.txt

package.json

Makefile

.gitignore

---

# Documentation

Generate documentation explaining

Folder purpose

Architecture

Backend flow

Frontend flow

Authentication flow

Database design

RAG design

Connector architecture

Deployment strategy

Coding standards

---

# Rules

Do NOT implement features.

Do NOT write business logic.

Do NOT connect APIs.

Do NOT create authentication implementation.

Only generate a professional enterprise project architecture with folders, starter files, configuration, database models, interface definitions, and detailed documentation.

The result should look like a production-ready SaaS project that can be developed module by module in future prompts.
=======
# 🎓 CampusAI - Enterprise AI Campus Assistant SaaS

CampusAI is a multi-tenant, enterprise-grade AI SaaS platform designed for higher education institutions. Each college gets an isolated, secure workspace with AI capabilities powered by RAG (Retrieval-Augmented Generation), connected to campus software systems (ERP, LMS, Library, Email, Documents).

---

## 🏛️ Monorepo Architecture

```
campus-ai/
├── apps/
│   ├── landing/          # Public marketing & pricing site (Next.js 15)
│   ├── student/          # Student web portal & AI chat (Next.js 15)
│   ├── admin/            # College admin control panel (Next.js 15)
│   └── super-admin/      # SaaS platform management (Next.js 15)
├── backend/              # FastAPI modular backend (Python 3.11)
├── packages/
│   ├── ui/               # Shared shadcn/ui React components
│   ├── types/            # Shared TypeScript type definitions
│   ├── auth/             # Shared RBAC & JWT token utilities
│   └── sdk/              # TypeScript API Client SDK
├── database/             # SQLAlchemy schemas & Alembic migrations
├── docker/               # Container configurations & scripts
├── docs/                 # System design & architecture documentation
├── scripts/              # Setup, seed, & utility scripts
└── storage/              # Local file system storage structure
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js >= 18.x & npm / pnpm
- Python >= 3.11 & virtualenv
- Docker & Docker Compose

### 1. Clone & Configure
```bash
cp .env.example .env
```

### 2. Start Services via Docker
```bash
make docker-up
```

### 3. Run Migrations
```bash
make db-migrate
```

### 4. Run Development Servers
```bash
make dev
```

- **Landing**: [http://localhost:3000](http://localhost:3000)
- **Student Portal**: [http://localhost:3001](http://localhost:3001)
- **College Admin**: [http://localhost:3002](http://localhost:3002)
- **Super Admin**: [http://localhost:3003](http://localhost:3003)
- **Backend Swagger API**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🔒 Multi-Tenant Security & Isolation
- **Database Level**: Foreign key isolation (`college_id`) on all campus tables.
- **Vector Database**: Dedicated ChromaDB collection namespace per college (`campus_ai_{college_id}`).
- **Authentication**: JWT token signed with institutional context and role-based permissions.

---

## 📚 Technical Documentation
For full architectural details, see the [`docs/`](./docs) directory:
- [System Architecture](./docs/architecture.md)
- [Backend Flow & APIs](./docs/backend_flow.md)
- [Frontend Portal Design](./docs/frontend_flow.md)
- [Authentication & RBAC](./docs/auth_flow.md)
- [Database Schema](./docs/database_design.md)
- [RAG Pipeline Design](./docs/rag_design.md)
- [Connector Architecture](./docs/connector_architecture.md)
- [Deployment Strategy](./docs/deployment_strategy.md)
- [Coding Standards](./docs/coding_standards.md)
>>>>>>> 11a42eb (feat: initial project bootstrap for CampusAI enterprise multi-tenant SaaS)
