
import json

from backend.app.database import SessionLocal
from backend.app.models import ResearchProjectDB, ResearchPaperDB


# Load the existing JSON library
with open("research_library.json", "r", encoding="utf-8") as file:
    library_data = json.load(file)


session = SessionLocal()

projects_added = 0
papers_added = 0
papers_skipped = 0

try:
    for project_data in library_data:

        project_name = project_data["project_name"]

        # Check whether the project already exists
        project = session.query(ResearchProjectDB).filter_by(
            project_name=project_name
        ).first()

        if project is None:
            project = ResearchProjectDB(
                project_name=project_name,
                project_question=project_data["project_question"]
            )

            session.add(project)
            session.flush()

            projects_added += 1

        # Import papers belonging to this project
        for paper_data in project_data.get("papers", []):

            filename = paper_data.get("filename") or ""
            file_hash = paper_data.get("file_hash") or ""
            title = paper_data.get("title") or ""

            # Prevent duplicate imports
            existing_paper = None

            if file_hash:
                existing_paper = session.query(
                    ResearchPaperDB
                ).filter_by(
                    project_id=project.id,
                    file_hash=file_hash
                ).first()

            elif filename:
                existing_paper = session.query(
                    ResearchPaperDB
                ).filter_by(
                    project_id=project.id,
                    filename=filename,
                    title=title
                ).first()

            if existing_paper:
                papers_skipped += 1
                continue

            # Convert year safely
            year = paper_data.get("year")

            if year is not None:
                try:
                    year = int(year)
                except (ValueError, TypeError):
                    year = None

            paper = ResearchPaperDB(
                project_id=project.id,
                title=title,
                author=paper_data.get("author"),
                year=year,
                doi=paper_data.get("doi"),
                journal_or_conference=paper_data.get(
                    "journal_or_conference"
                ),
                abstract=paper_data.get("abstract"),
                publication_url=paper_data.get("publication_url"),
                filename=filename,
                file_hash=file_hash,
                extracted_text=paper_data.get("extracted_text"),
                pages=paper_data.get("pages")
            )

            session.add(paper)
            papers_added += 1

    # Save everything together
    session.commit()

    print("\n========== MIGRATION SUMMARY ==========")
    print("Projects added:", projects_added)
    print("Papers added:", papers_added)
    print("Duplicate papers skipped:", papers_skipped)
    print("Migration completed successfully!")

except Exception as error:
    session.rollback()
    print("Migration failed:", error)

finally:
    session.close()
