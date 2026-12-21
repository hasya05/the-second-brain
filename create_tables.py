
from backend.app.database import engine, Base
from backend.app.models import ResearchProjectDB, ResearchPaperDB

# Create all registered database tables
Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
