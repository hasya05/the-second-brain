# The Second Brain 🧠

**Research Intelligence Studio**

The Second Brain is a research management application designed to help students and researchers organise academic papers, extract useful information, and build a structured research workspace.

The long-term vision is to transform scattered research documents into interconnected knowledge that makes literature exploration and research analysis easier.

## Problem Statement

Academic research often involves managing multiple PDF papers, manually extracting information, searching across documents, and identifying relationships between studies.

The Second Brain aims to simplify this workflow through a centralised research workspace.

## Current Features

- Create and manage research projects.
- Associate research questions with projects.
- Import academic PDF documents.
- Extract PDF text and metadata using PyMuPDF.
- Calculate SHA-256 file hashes.
- Detect duplicate PDF uploads within a project.
- Store project and paper information in PostgreSQL.
- Retrieve project details and associated papers through REST APIs.
- Migrate an existing JSON research library into PostgreSQL.

## Technology Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- PyMuPDF
- Pydantic

### Database
- PostgreSQL
- Psycopg

### Development Tools
- Git and GitHub
- Swagger UI
- Python virtual environment

### Frontend
- Frontend development is planned as part of the application roadmap.

## Project Structure

\\\	ext
the-second-brain/
├── backend/
│   └── app/
│       ├── services/
│       │   └── importer.py
│       ├── api.py
│       ├── database.py
│       ├── main.py
│       └── models.py
├── docs/
├── frontend/
├── readme/
├── sample_data/
│   └── sample_paper.pdf
├── .env.example
├── .gitignore
├── requirements.txt
├── create_tables.py
├── inspect_library.py
├── migrate_json_to_db.py
├── test_db_connection.py
└── verify_database.py
\\\

## Installation and Setup

### 1. Clone the repository

\\\ash
git clone YOUR_GITHUB_REPOSITORY_URL
cd the-second-brain
\\\

### 2. Create a virtual environment

\\\ash
python -m venv venv
\\\

### 3. Activate the environment

Windows PowerShell:

\\\powershell
.\\venv\\Scripts\\Activate.ps1
\\\

### 4. Install dependencies

\\\ash
python -m pip install -r requirements.txt
\\\

### 5. Configure environment variables

Create a local \.env\ file:

\\\env
DB_USER=postgres
DB_PASSWORD=your_local_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=second_brain
\\\

Never commit your actual \.env\ file or database password.

### 6. Create the PostgreSQL database

Create a PostgreSQL database named:

\\\	ext
second_brain
\\\

Make sure PostgreSQL is running before starting the application.

### 7. Create database tables

\\\ash
python create_tables.py
\\\

## Running the Backend

Start the FastAPI development server:

\\\ash
uvicorn backend.app.api:app --reload
\\\

The API will be available at:

- API root: http://127.0.0.1:8000/
- Interactive API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API health and welcome message |
| GET | /projects | Retrieve all research projects |
| GET | /projects/{project_name} | Retrieve a project and its papers |
| POST | /projects | Create a research project |
| POST | /projects/{project_name}/papers/upload | Upload a PDF to a project |

## Database Design

### Research Projects

Stores:
- Project ID
- Project name
- Research question

### Research Papers

Stores:
- Paper ID
- Associated project ID
- Title
- Author
- Publication year
- DOI
- Journal or conference
- Abstract
- Publication URL
- Filename
- SHA-256 file hash
- Extracted text
- Page information

Each research paper belongs to a research project.

## Development Roadmap

- [x] Python research library foundation
- [x] PDF text extraction
- [x] FastAPI backend foundation
- [x] PostgreSQL database integration
- [x] SQLAlchemy database models
- [x] JSON-to-PostgreSQL migration
- [x] Research project creation API
- [x] PDF upload and retrieval APIs
- [x] Duplicate PDF detection
- [ ] Improved research metadata extraction
- [ ] Structured paper analysis
- [ ] Multi-paper comparison engine
- [ ] Research question answering with citations
- [ ] Frontend integration
- [ ] End-to-end testing

## Project Status

The backend foundation, PostgreSQL integration, project management APIs, PDF upload, retrieval, and duplicate detection are implemented.

Research comparison, AI-powered question answering, and frontend integration are planned for subsequent development stages.

---

**The Second Brain — Turning research papers into structured knowledge.**
