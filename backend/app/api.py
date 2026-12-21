
import shutil
import tempfile
import hashlib
from pathlib import Path

from fastapi import FastAPI, HTTPException, UploadFile, File, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.app.database import SessionLocal
from backend.app.models import ResearchProjectDB, ResearchPaperDB
from backend.app.services.importer import extract_pdf


app = FastAPI(
    title="The Second Brain API",
    description="Research Intelligence Studio",
    version="1.0.0"
)


# Database session dependency
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# Request model
class ProjectCreate(BaseModel):
    project_name: str
    project_question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to The Second Brain!",
        "status": "API is running",
        "database": "PostgreSQL"
    }


# 1. Get all research projects
@app.get("/projects")
def get_projects(db: Session = Depends(get_db)):

    projects = db.query(ResearchProjectDB).all()

    return [
        {
            "id": project.id,
            "project_name": project.project_name,
            "project_question": project.project_question,
            "paper_count": len(project.papers)
        }
        for project in projects
    ]


# 2. Get details of one project
@app.get("/projects/{project_name}")
def get_project(
    project_name: str,
    db: Session = Depends(get_db)
):

    project = db.query(ResearchProjectDB).filter_by(
        project_name=project_name
    ).first()

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    return {
        "project_name": project.project_name,
        "project_question": project.project_question,
        "papers": [
            {
                "title": paper.title,
                "author": paper.author,
                "year": paper.year,
                "doi": paper.doi,
                "abstract": paper.abstract,
                "filename": paper.filename,
                "page_count": len(paper.pages or [])
            }
            for paper in project.papers
        ]
    }


# 3. Create a research project
@app.post("/projects", status_code=201)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db)
):

    name = project_data.project_name.strip()
    question = project_data.project_question.strip()

    if not name or not question:
        raise HTTPException(
            status_code=400,
            detail="Project name and research question are required."
        )

    existing = db.query(ResearchProjectDB).filter_by(
        project_name=name
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="A project with this name already exists."
        )

    project = ResearchProjectDB(
        project_name=name,
        project_question=question
    )

    db.add(project)
    db.commit()
    db.refresh(project)

    return {
        "message": "Project created successfully!",
        "project_id": project.id,
        "project_name": project.project_name
    }


# 4. Upload a PDF into a research project
@app.post("/projects/{project_name}/papers/upload")
def upload_paper(
    project_name: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    project = db.query(ResearchProjectDB).filter_by(
        project_name=project_name
    ).first()

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    try:
        with tempfile.TemporaryDirectory() as temp_dir:

            safe_filename = Path(file.filename).name
            temp_path = Path(temp_dir) / safe_filename

            with open(temp_path, "wb") as destination:
                shutil.copyfileobj(file.file, destination)

            file_hash = hashlib.sha256(
                temp_path.read_bytes()
            ).hexdigest()

            # Check for duplicate PDF in this project
            existing = db.query(ResearchPaperDB).filter_by(
                project_id=project.id,
                file_hash=file_hash
            ).first()

            if existing:
                raise HTTPException(
                    status_code=409,
                    detail="This paper has already been imported."
                )

            extracted_info = extract_pdf(str(temp_path))

            paper = ResearchPaperDB(
                project_id=project.id,
                title=extracted_info.get("title") or safe_filename,
                author=extracted_info.get("author"),
                doi=extracted_info.get("doi"),
                abstract=extracted_info.get("abstract"),
                filename=safe_filename,
                file_hash=file_hash,
                extracted_text=extracted_info.get("content"),
                pages=extracted_info.get("pages")
            )

            db.add(paper)
            db.commit()
            db.refresh(paper)

            return {
                "message": "PDF imported successfully!",
                "paper_id": paper.id,
                "filename": paper.filename,
                "project_name": project.project_name
            }

    except HTTPException:
        raise

    except Exception as error:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=f"PDF import failed: {str(error)}"
        )

    finally:
        file.file.close()
