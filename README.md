# LOKSETU - AI-Powered Civic Grievance Redressal Platform

LOKSETU is an intelligent civic governance platform designed for the Chandigarh Municipal Corporation. It leverages a LangGraph-based multi-agent orchestration system to automatically triage, route, and resolve citizen grievances. The platform supports multi-modal complaint filing (text, voice, image), multi-language interfaces (English, Hindi, Punjabi), and provides predictive analytics for proactive city management.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
  - [Frontend Stack](#frontend-stack)
  - [Backend & AI Stack](#backend--ai-stack)
  - [LangGraph Debate Orchestrator](#langgraph-debate-orchestrator)
- [Directory Structure](#directory-structure)
- [Database Schema](#database-schema)
- [Environment Configuration](#environment-configuration)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Backend Setup](#backend-setup)
  - [Database Setup](#database-setup)
  - [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Scripts Reference](#scripts-reference)
- [License](#license)

---

## Overview

LOKSETU addresses the gap between citizens and municipal governance through an AI-first approach. Citizens can file grievances using text, voice, or image inputs in their preferred language. The system uses a LangGraph-powered multi-agent debate framework where specialized AI agents (Policy Enforcer, Evidence Reviewer, Citizen Advocate, Skeptic) analyze each complaint and reach a consensus-driven resolution. The platform also provides administrators with a City Command Center featuring real-time analytics, civic health scoring, and root cause analysis.

---

## Key Features

- **Multi-Modal Complaint Filing**: Submit grievances via text, voice recordings, or image captures. The AI processes images to auto-classify issues and extract relevant details.

- **Multi-Language Support**: Full interface translations for English, Hindi, and Punjabi. The AI chatbot auto-detects and responds in the citizen's preferred language.

- **LangGraph Debate Orchestration**: A multi-agent AI system comprising Policy Enforcer, Evidence Reviewer, Citizen Advocate, and Skeptic agents that collaboratively analyze each complaint before reaching a final decision.

- **RAG-Enhanced Knowledge Base**: Retrieval-Augmented Generation over Chandigarh-specific municipal documents including bylaws, SOPs, government schemes, and RTI guidelines.

- **Smart Triage and Routing**: Automatic urgency scoring using keyword heuristics, SLA cross-referencing, and department assignment based on the city department directory.

- **Analytics and Intelligence**: Civic health scoring per sector, root cause analysis, time-series trend tracking, and geographical heatmap visualization.

- **City Command Center**: Administrative dashboard with a master grievance registry, search functionality, and per-complaint orchestration controls.

- **Citizen Dashboard**: Personal dashboard for tracking complaint status, viewing history, and filing new grievances.

---

## System Architecture

### Frontend Stack

- **Framework**: Next.js 16 (App Router architecture)
- **Language**: TypeScript
- **Styling**: Tailwind CSS v4, shadcn/ui component library
- **State Management**: React hooks, NextAuth.js session management
- **Charts**: Recharts for analytics visualizations
- **Maps**: Leaflet + react-leaflet for geographical heatmaps
- **AI SDK**: Vercel AI SDK (@ai-sdk/amazon-bedrock, @ai-sdk/openai) for client-side AI integration
- **Forms**: React Hook Form with Zod validation

### Backend & AI Stack

- **Python Backend**: FastAPI server (port 8000)
- **AI Orchestration**: LangGraph (StateGraph-based multi-agent workflow)
- **LLM Providers**: Google Gemini 2.5 Flash, Amazon Bedrock (Nova Lite, Nova Pro, Mistral Large)
- **Vector Store**: FAISS with Google Generative AI Embeddings (text-embedding-004)
- **Document Processing**: docx2txt for DOCX parsing, RecursiveCharacterTextSplitter for chunking
- **Database**: MongoDB with Prisma ORM (Node.js) + Motor (async Python MongoDB driver)

### LangGraph Debate Orchestrator

The workflow consists of five specialized AI agents:

1. **Policy Enforcer**: Cross-references complaints against municipal bylaws. Calls `rag_bylaws` to find relevant legal sections and `classify_urgency` for severity scoring.

2. **Evidence Reviewer**: Evaluates physical context and SLA compliance. Calls `rag_sops` for SLA timelines and `search_sector_history` for recurrence patterns.

3. **Citizen Advocate**: Argues for citizen relief. Calls `rag_schemes` for entitlement verification and `fetch_department` for routing identification.

4. **Skeptic (Devil's Advocate)**: Stress-tests the complaint for jurisdiction validity and frivolous patterns using `rag_bylaws` and `search_sector_history`.

5. **Chief Coordinator**: Reviews all agent inputs, confirms department routing, and produces a binding final decision with a status of NEEDS_INFO, ESCALATED, ASSIGNED, or REJECTED.

---

## Directory Structure

```text
DELHI_28/
├── backend/
│   ├── main.py                    # FastAPI server entry point
│   ├── orchestrator.py            # LangGraph debate workflow & tool registry
│   ├── ingest_docs.py             # FAISS vector store ingestion pipeline
│   ├── test_bedrock_chat.py       # Bedrock model integration tests
│   ├── test_llama.py              # LLM test scripts
│   ├── test_rag.py                # RAG retrieval tests
│   ├── test_stream.py             # Streaming response tests
│   ├── patch_clear_edit.py        # MongoDB patch scripts
│   ├── patch_page.py
│   ├── patch2.py
│   └── docs/
│       ├── category_a_rag_knowledge_base/
│       │   ├── CHD_Municipal_Bylaws_and_Acts.docx
│       │   ├── CHD_PWD_PublicHealth_SOPs.docx
│       │   └── CHD_Govt_Schemes_RTI_Guidelines.docx
│       ├── category_b_platform_master_data/
│       │   ├── department_taxonomy.json
│       │   └── sector_demographics.json
│       └── category_c_historical_grievances/
│           └── historical_grievances_500.csv
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx               # Landing page
│   │   ├── layout.tsx             # Root layout
│   │   ├── providers.tsx          # Client-side providers
│   │   ├── globals.css            # Global styles
│   │   ├── login/                 # Authentication page
│   │   ├── dashboard/             # Citizen dashboard pages
│   │   ├── complaint/             # Complaint detail pages
│   │   ├── admin/                 # Admin area (dashboard, analytics, complaints)
│   │   └── api/                   # API route handlers
│   ├── components/                # Reusable React components
│   │   ├── ui/                    # shadcn/ui components
│   │   ├── Navbar.tsx
│   │   ├── TrackComplaint.tsx
│   │   └── MapSelector.tsx
│   ├── contexts/
│   │   └── LanguageContext.tsx    # Multi-language provider
│   ├── lib/
│   │   ├── auth.ts               # NextAuth configuration
│   │   ├── prisma.ts             # Prisma client
│   │   └── utils.ts              # Utility functions
│   └── prisma/
│       ├── schema.prisma         # Database schema
│       └── seed.ts               # Seed data
│
├── README.md
└── .gitignore
```

---

## Database Schema

The system uses MongoDB with the following models defined in Prisma:

| Model | Description | Key Fields |
|---|---|---|
| **User** | Registered citizens and administrators | `phone`, `email`, `password`, `role` (CITIZEN, ADMIN, DEPARTMENT_HEAD) |
| **Complaint** | Core grievance entity | `title`, `description`, `category`, `status`, `urgency`, `sentiment`, `source` |
| **Sector** | Chandigarh sector/ward definitions | `code`, `name`, `number`, `score` (civic health), `population` |
| **Department** | Municipal department directory | `code`, `name`, `description` |
| **Employee** | Department staff members | `name`, `roleRank`, `isAvailable` |
| **Document** | Uploaded evidence files | `filePath`, `fileType` (image, PDF) |
| **Action** | Complaint action history | `description`, `createdAt` |
| **DebateLog** | AI agent deliberation traces | `agentName`, `message`, `metadata` |

---

## Environment Configuration

Create a `.env` file in the `backend/` directory and configure:

```env
# Google Gemini API Key
GEMINI_API_KEY="your-gemini-api-key"

# AWS Bedrock Configuration
AWS_REGION="us-east-1"
AWS_ACCESS_KEY_ID="your-aws-access-key"
AWS_SECRET_ACCESS_KEY="your-aws-secret-key"

# MongoDB Connection URI
DATABASE_URL="mongodb://localhost:27017/loksetu"
```

Create a `.env` file in the `frontend/` directory and configure:

```env
# MongoDB Connection URI
DATABASE_URL="mongodb://localhost:27017/loksetu"

# NextAuth Configuration
NEXTAUTH_URL="http://localhost:3000"
NEXTAUTH_SECRET="your-generated-nextauth-secret"
```

---

## Getting Started

### Prerequisites

- **Node.js**: Version 18 or higher
- **Python**: Version 3.10 or higher
- **MongoDB**: A running MongoDB instance (local or Atlas)
- **AWS Account**: With Bedrock access enabled for Nova and Mistral models
- **Google API Key**: With Gemini API access

### Installation

1. Clone the repository:
   ```bash
   cd DELHI_28
   ```

2. Install frontend dependencies:
   ```bash
   cd frontend
   npm install
   ```

3. Set up the Python backend virtual environment:
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

### Backend Setup

1. Configure environment variables in `backend/.env` as shown above.

2. (Optional) Ingest municipal documents into the FAISS vector store:
   ```bash
   cd backend
   python ingest_docs.py
   ```
   This processes DOCX files from `backend/docs/category_a_rag_knowledge_base/` and builds a FAISS index at `backend/vector_store/`.

3. Start the FastAPI server:
   ```bash
   cd backend
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

### Database Setup

1. Generate the Prisma client and sync schema:
   ```bash
   cd frontend
   npx prisma generate
   npx prisma db push
   ```

2. (Optional) Seed the database with sample data:
   ```bash
   cd frontend
   npx tsx prisma/seed.ts
   ```

### Running the Application

1. Start the Python backend (as described above).

2. Start the Next.js development server:
   ```bash
   cd frontend
   npm run dev
   ```

3. Open [http://localhost:3000](http://localhost:3000) in your browser.

---

## API Endpoints

### Frontend (Next.js Route Handlers)

| Endpoint | Method | Description |
|---|---|---|
| `/api/auth/[...nextauth]` | All | NextAuth.js authentication (credentials, credentials-based) |
| `/api/chat` | POST | AI chat endpoint (proxies to Python backend) |
| `/api/complaints` | GET, POST | List citizen's complaints, file new complaint |
| `/api/complaints/[id]` | GET | Get complaint details |
| `/api/departments` | GET | List municipal departments |
| `/api/upload` | POST | Upload complaint evidence files |
| `/api/vision` | POST | Process image-based complaint (proxies to Python) |
| `/api/admin/complaints` | GET | Admin: list all complaints |
| `/api/admin/complaints/[id]` | GET, DELETE | Admin: view or delete complaint |
| `/api/admin/complaints/[id]/orchestrate` | POST | Admin: trigger LangGraph orchestration |
| `/api/admin/analytics/*` | GET | Analytics endpoints (civic health, heatmap, root cause, time series) |

### Backend (Python FastAPI)

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Health check |
| `/orchestrate` | POST | Run LangGraph debate orchestration |
| `/chat` | POST | AI conversational complaint filing endpoint |
| `/vision` | POST | Image analysis for civic issue classification |
| `/analytics/root-cause` | POST | Root cause analysis for a given sector |

---

## Scripts Reference

### Frontend

- `npm run dev` - Start Next.js development server with hot reload
- `npm run build` - Compile and build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint code quality checks

### Backend

- `python ingest_docs.py` - Build/update FAISS vector store from DOCX documents
- `python test_rag.py` - Test RAG retrieval functionality
- `python test_bedrock_chat.py` - Test Bedrock model connectivity
- `uvicorn main:app --reload` - Start FastAPI development server

---

## License

This project is licensed under the MIT License.