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
