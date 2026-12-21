
from backend.app.database import SessionLocal
from backend.app.models import ResearchProjectDB, ResearchPaperDB

session = SessionLocal()

try:
    projects = session.query(ResearchProjectDB).all()

    print("\n========== POSTGRESQL VERIFICATION ==========")
    print("Total projects:", len(projects))

    total_papers = 0

    for project in projects:
        paper_count = session.query(ResearchPaperDB).filter_by(
            project_id=project.id
        ).count()

        total_papers += paper_count

        print("\nProject:", project.project_name)
        print("Research question:", project.project_question)
        print("Number of papers:", paper_count)

    print("\nTotal papers:", total_papers)
    print("\nDatabase verification completed!")

finally:
    session.close()
