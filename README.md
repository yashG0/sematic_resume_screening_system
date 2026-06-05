# AI Resume Ranker / Semantic Candidate Search Engine

## Overview

A recruiter-focused platform that helps organizations search large candidate databases using semantic AI-powered matching.

Instead of manually reviewing hundreds or thousands of resumes, recruiters upload candidate resumes once into the system. When a new job opening arrives, the recruiter uploads a Job Description (JD), and the system automatically ranks the most relevant candidates based on semantic similarity and skill matching.

The goal is to dramatically reduce manual resume screening time while providing explainable candidate recommendations.

---

# Problem Statement

Recruiters often manage large collections of candidate resumes.

Typical workflow today:

* Receive a new Job Description
* Search through hundreds or thousands of resumes
* Manually review candidate profiles
* Compare skills and experience
* Shortlist candidates

This process is:

* Time consuming
* Repetitive
* Difficult to scale
* Prone to human bias
* Inefficient for large candidate databases

The system aims to automate candidate discovery and ranking using semantic search techniques.

---

# Target User

Primary User:

* Recruiter
* Talent Acquisition Team
* HR Department

Secondary User:

* Hiring Managers

---

# Core Idea

The system maintains a searchable candidate database.

Candidate resumes are processed once:

Resume PDF
→ Text Extraction
→ Metadata Extraction
→ Embedding Generation
→ Database Storage

When a recruiter uploads a Job Description:

Job Description
→ Text Extraction
→ Embedding Generation
→ Candidate Search
→ Candidate Ranking
→ Match Report

The recruiter receives a ranked list of candidates instead of manually reviewing resumes.

---

# Candidate Ingestion Pipeline

## Single Resume Upload

Use Case:

* Recruiter receives a new resume
* Candidate applies for a job

Workflow:

Resume PDF
→ Extract Text
→ Extract Candidate Information
→ Generate Embedding
→ Store Candidate

---

## Bulk Resume Upload

Use Case:

* Initial database onboarding
* Resume migration
* Resume import from existing systems

Workflow:

Multiple PDFs
→ Queue Processing
→ Parse Resumes
→ Generate Embeddings
→ Store Candidates

Supported Inputs:

* Multiple PDF Upload
* ZIP Archive (Future)

---

# Metadata Extraction

The system should extract structured information from resumes.

## Candidate Information

* Full Name
* Email Address
* Phone Number
* LinkedIn URL
* GitHub URL

## Skills

Examples:

* Python
* FastAPI
* Django
* Flask
* PostgreSQL
* MongoDB
* Docker
* Kubernetes
* AWS
* Linux
* Git

## Experience

Examples:

* Total Years of Experience
* Previous Roles
* Current Role

## Education

Examples:

* Degree
* Institution
* Graduation Year

---

# Candidate Document Structure

Each candidate stored in MongoDB should contain:

* Candidate Name
* Email
* Phone Number
* LinkedIn
* GitHub
* Skills
* Experience
* Education
* Resume Text
* Resume File Path
* Embedding Vector
* Created At
* Updated At

---

# Job Description Processing

Recruiter uploads a Job Description.

Supported Formats:

* PDF
* Plain Text

Workflow:

Job Description
→ Extract Text
→ Generate Embedding
→ Candidate Matching

---

# Candidate Ranking Engine

The ranking system compares:

Job Description Embedding
↔ Candidate Embeddings

Using:

* Sentence Transformers
* Cosine Similarity

The system returns candidates sorted by relevance.

---

# Search Result Example

Candidate: John Doe

Score: 92%

Email:
[john@example.com](mailto:john@example.com)

Phone:
+91XXXXXXXXXX

Experience:
5 Years

Skills:
Python
FastAPI
PostgreSQL
Docker

Matched Skills:
✓ Python
✓ FastAPI
✓ PostgreSQL
✓ Docker

Missing Skills:
✗ AWS

Resume:
john_doe_resume.pdf

---

# Explainable Ranking

The system should not return only a score.

The recruiter must understand:

Why a candidate was ranked highly.

The report should include:

* Ranking Score
* Matched Skills
* Missing Skills
* Candidate Contact Information
* Experience Summary
* Education Summary

---

# API Features (V1)

## Candidate Management

* Upload Single Resume
* Upload Multiple Resumes
* Get Candidate Details
* List Candidates
* Delete Candidate

## Recruitment Search

* Upload Job Description
* Rank Candidates
* Generate Match Report

---

# Technical Architecture

## Backend

* FastAPI

## Database

* MongoDB

## MongoDB Driver

* Official Async PyMongo Driver

## Embeddings

* Sentence Transformers

Model:

all-MiniLM-L6-v2

## PDF Processing

* PyMuPDF

## Validation

* Pydantic

## Dependency Management

* uv

## Containerization

* Docker / Podman

---

# System Architecture

Routes
↓
Services
↓
Repositories
↓
MongoDB

Rules:

* Routes must not access MongoDB directly.
* Repositories must not contain business logic.
* Services contain business logic.
* Embedding generation is centralized.
* Database operations are isolated.

---

# Performance Goals

* Fast API Response Time
* Single Model Load During Startup
* Reusable Embedding Service
* Async Database Operations
* Scalable Candidate Search
* Efficient Bulk Resume Processing

---

# Future Enhancements

## Candidate Dashboard

Candidate profile management.

## Authentication

* Recruiter Login
* Organization Accounts

## Advanced Skill Extraction

AI-assisted metadata extraction.

## Vector Search

Possible future integrations:

* MongoDB Atlas Vector Search
* Qdrant
* Weaviate
* pgvector

## Analytics

* Candidate Trends
* Skill Gap Analysis
* Hiring Insights

## Export Features

* PDF Reports
* CSV Reports
* Excel Reports

---

# Non-Goals (V1)

The first version will NOT include:

* LLM Chat Assistant
* Resume Generation
* Interview Scheduling
* Candidate Messaging
* Complex ATS Workflows
* Multi-Tenant Organizations

These can be added later.

---

# Final Goal

Build a modern, scalable, recruiter-focused semantic candidate search platform that enables recruiters to instantly identify the most relevant candidates from large resume databases using AI-powered semantic matching and explainable ranking.
