
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    JSON
)
from sqlalchemy.orm import relationship

from backend.app.database import Base

# Research Project Table
class ResearchProjectDB(Base):
    __tablename__ = "research_projects"

    id = Column(Integer, primary_key=True, index=True)

    project_name = Column(
        String(255),
        unique=True,
        nullable=False
    )

    project_question = Column(Text, nullable=False)

    # One project can contain multiple papers
    papers = relationship(
        "ResearchPaperDB",
        back_populates="project",
        cascade="all, delete-orphan"
    )

# Research Paper Table
class ResearchPaperDB(Base):
    __tablename__ = "research_papers"

    id = Column(Integer, primary_key=True, index=True)

    project_id = Column(
        Integer,
        ForeignKey("research_projects.id"),
        nullable=False
    )

    title = Column(String(500))
    author = Column(String(500))
    year = Column(Integer)

    doi = Column(String(255))
    journal_or_conference = Column(String(500))
    abstract = Column(Text)

    publication_url = Column(String(1000))
    filename = Column(String(500))
    file_hash = Column(String(64))

    extracted_text = Column(Text)

    # Stores extracted page information as JSON
    pages = Column(JSON)

    # Link back to the research project
    project = relationship(
        "ResearchProjectDB",
        back_populates="papers"
    )