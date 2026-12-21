import json
import hashlib
from pathlib import Path
from backend.app.services.importer import extract_pdf

BASE_DIR = Path(__file__).resolve().parents[2]
LIBRARY_FILE = BASE_DIR / "research_library.json"


# ==========================================
# DOI NORMALIZATION
# ==========================================

def normalize_doi(doi):
    """Convert common DOI URL formats into a canonical DOI string."""

    if not doi:
        return ""

    doi = doi.strip().lower()

    prefixes = [
        "https://doi.org/",
        "http://doi.org/",
        "https://dx.doi.org/",
        "http://dx.doi.org/",
        "doi:"
    ]

    for prefix in prefixes:
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
            break

    return doi.strip().rstrip("/")


# ==========================================
# RESEARCH PAPER
# ==========================================

class ResearchPaper:

    def __init__(
        self,
        title,
        author,
        year,
        doi="",
        journal_or_conference="",
        abstract="",
        publication_url="",
        filename="",
        file_hash="",
        extracted_text="",
        pages=None
    ):
        self.title = title
        self.author = author
        self.year = year
        self.doi = doi
        self.journal_or_conference = journal_or_conference
        self.abstract = abstract
        self.publication_url = publication_url
        self.filename = filename
        self.file_hash = file_hash
        self.extracted_text = extracted_text
        self.pages = pages if pages is not None else []

    def display_details(self):
        print("\n========== PAPER DETAILS ==========")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Year: {self.year}")
        print(f"DOI: {self.doi or 'Not provided'}")
        print(
            f"Journal/Conference: "
            f"{self.journal_or_conference or 'Not provided'}"
        )
        print(f"Abstract: {self.abstract or 'Not provided'}")
        print(f"Publication URL: {self.publication_url or 'Not provided'}")
        print(f"Filename: {self.filename or 'Not provided'}")
        print(f"Page count: {len(self.pages)}")
        print(
            f"Extracted text available: "
            f"{'Yes' if self.extracted_text else 'No'}"
        )
        print("===================================")

    def update_details(
        self,
        title=None,
        author=None,
        year=None,
        doi=None,
        journal_or_conference=None,
        abstract=None,
        publication_url=None
    ):
        if title is not None:
            self.title = title

        if author is not None:
            self.author = author

        if year is not None:
            self.year = year

        if doi is not None:
            self.doi = doi

        if journal_or_conference is not None:
            self.journal_or_conference = journal_or_conference

        if abstract is not None:
            self.abstract = abstract

        if publication_url is not None:
            self.publication_url = publication_url

        print("Paper details updated!")


# ==========================================
# RESEARCH PROJECT
# ==========================================

class ResearchProject:

    def __init__(self, project_name, project_question):
        self.project_name = project_name
        self.project_question = project_question
        self.papers = []

    def add_paper(self, paper):
        self.papers.append(paper)
        print("Paper added successfully!")

    def display_project(self):
        print(f"\nProject: {self.project_name}")
        print(f"Research Question: {self.project_question}")
        print(f"Number of Papers: {len(self.papers)}")

    def display_papers(self):
        if not self.papers:
            print("No papers available.")
            return

        for index, paper in enumerate(self.papers):
            print(f"\nIndex: {index}")
            paper.display_details()

    def remove_paper_by_index(self):
        if not self.papers:
            print("No papers available to remove.")
            return

        self.display_papers()

        try:
            index = int(input("Enter paper index to remove: "))
            removed = self.papers.pop(index)
            print(f"Removed: {removed.title}")

        except ValueError:
            print("Please enter a valid number.")

        except IndexError:
            print("Paper index does not exist.")

    def search_paper(self, search_title):
        search_title = search_title.strip().lower()

        matches = [
            paper for paper in self.papers
            if search_title in paper.title.lower()
        ]

        if not matches:
            print("Paper not found.")
            return

        for paper in matches:
            paper.display_details()

    def search_by_author(self, search_author):
        search_author = search_author.strip().lower()
        found = False

        for paper in self.papers:
            if search_author in paper.author.lower():
                paper.display_details()
                found = True

        if not found:
            print("No papers found by this author.")

    def search_by_year(self, search_year):
        found = False

        for paper in self.papers:
            if paper.year == search_year:
                paper.display_details()
                found = True

        if not found:
            print("No papers found from this year.")

    def update_paper(self):
        if not self.papers:
            print("No papers available to update.")
            return

        self.display_papers()

        try:
            index = int(input("Enter paper index to update: "))
            paper = self.papers[index]

            print("Leave a field blank to keep its current value.")

            title = input("New title: ").strip()
            author = input("New author: ").strip()
            year_input = input("New year: ").strip()
            doi = input("New DOI: ").strip()
            journal = input("New journal/conference: ").strip()
            abstract = input("New abstract: ").strip()
            url = input("New publication URL: ").strip()

            year = int(year_input) if year_input else None

            paper.update_details(
                title=title or None,
                author=author or None,
                year=year,
                doi=doi or None,
                journal_or_conference=journal or None,
                abstract=abstract or None,
                publication_url=url or None
            )

        except ValueError:
            print("Invalid number or year.")

        except IndexError:
            print("Invalid paper index.")


# ==========================================
# RESEARCH LIBRARY
# ==========================================

class ResearchLibrary:

    def __init__(self):
        self.projects = []

    # --------------------------------------
    # PROJECT MANAGEMENT
    # --------------------------------------

    def add_project(self, project):
        if self.find_project(project.project_name):
            print("A project with this name already exists.")
            return False

        self.projects.append(project)
        print("Project added successfully!")
        return True

    def display_projects(self):
        if not self.projects:
            print("No projects available.")
            return

        for index, project in enumerate(self.projects):
            print(f"\nProject Index: {index}")
            project.display_project()

    def find_project(self, project_name):
        for project in self.projects:
            if project.project_name.strip().lower() == project_name.strip().lower():
                return project

        return None

    def import_pdf_to_project(self, project_name, filepath):
        project = self.find_project(project_name)

        if project is None:
            print("Project not found.")
            return False

        print("Project found!")

        extracted_info = extract_pdf(str(filepath))
        calculated_hash = self.calculate_file_hash(filepath)

        if self.check_duplicate_paper(
            title=extracted_info["title"],
            filename=extracted_info["filename"],
            file_hash=calculated_hash,
            doi=extracted_info.get("doi", "")
        ):
            print("Duplicate paper detected. Import aborted.")
            return False

        research_paper = ResearchPaper(
            title=extracted_info["title"],
            author=extracted_info["author"],
            year=extracted_info.get("year", None),
            doi=extracted_info.get("doi", ""),
            journal_or_conference=extracted_info.get("journal_or_conference", ""),
            abstract=extracted_info.get("abstract", ""),
            publication_url=extracted_info.get("publication_url", ""),
            filename=extracted_info["filename"],
            file_hash=calculated_hash,
            extracted_text=extracted_info["content"],
            pages=extracted_info["pages"]
        )

        project.papers.append(research_paper)

        print("Paper imported successfully!")
        return True

    # --------------------------------------
    # DUPLICATE DETECTION
    # --------------------------------------

    def check_duplicate_hash(self, file_hash):
        if not file_hash:
            return False

        for project in self.projects:
            for paper in project.papers:
                if paper.file_hash == file_hash:
                    return True

        return False

    def check_duplicate_filename(self, filename):
        if not filename:
            return False

        filename = filename.strip().lower()

        for project in self.projects:
            for paper in project.papers:
                if paper.filename and paper.filename.strip().lower() == filename:
                    return True

        return False

    def check_duplicate_paper(
        self,
        title,
        filename="",
        file_hash="",
        doi="",
        journal_or_conference="",
        abstract="",
        publication_url=""
    ):
        title = (title or "").strip().lower()
        filename = (filename or "").strip().lower()
        normalized_doi = normalize_doi(doi)

        for project in self.projects:
            for paper in project.papers:

                existing_doi = normalize_doi(paper.doi)

                # Strong duplicate identifiers
                if normalized_doi and existing_doi == normalized_doi:
                    print("Duplicate DOI detected!")
                    return True

                if file_hash and paper.file_hash == file_hash:
                    print("Duplicate file hash detected!")
                    return True

                # Possible duplicate indicators
                if title and paper.title.strip().lower() == title:
                    print("Possible duplicate title detected!")
                    return True

                if filename and paper.filename:
                    if paper.filename.strip().lower() == filename:
                        print("Duplicate filename detected!")
                        return True

        return False

    # --------------------------------------
    # BATCH PDF IMPORT
    # --------------------------------------

    def import_multiple_pdfs(self, project_name, folder_path):
        folder = Path(folder_path)

        if not folder.exists() or not folder.is_dir():
            print("Invalid folder path.")
            return False

        pdf_files = [
            file for file in folder.iterdir()
            if file.is_file() and file.suffix.lower() == ".pdf"
        ]

        if not pdf_files:
            print("No PDF files found in this folder.")
            return False

        successful = 0
        failed = 0

        print(f"Found {len(pdf_files)} PDF files.")

        for pdf_file in pdf_files:
            print(f"\nImporting: {pdf_file.name}")

            try:
                result = self.import_pdf_to_project(
                    project_name,
                    str(pdf_file)
                )

                if result:
                    successful += 1
                else:
                    failed += 1

            except (ValueError, OSError) as error:
                print(f"Could not import {pdf_file.name}: {error}")
                failed += 1

        print("\n========== IMPORT SUMMARY ==========")
        print(f"Total PDFs: {len(pdf_files)}")
        print(f"Successfully imported: {successful}")
        print(f"Skipped/failed: {failed}")

        return successful > 0

    # --------------------------------------
    # FILE HASH CALCULATION
    # --------------------------------------

    def calculate_file_hash(self, filepath):
        sha256 = hashlib.sha256()

        with open(filepath, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    # --------------------------------------
    # ADD PAPER THROUGH LIBRARY
    # --------------------------------------

    def add_paper_to_project(self, project_name, paper):
        project = self.find_project(project_name)

        if not project:
            print("Project not found.")
            return False

        is_duplicate = self.check_duplicate_paper(
            title=paper.title,
            filename=paper.filename,
            file_hash=paper.file_hash,
            doi=paper.doi
        )

        if is_duplicate:
            print("Paper was not added.")
            return False

        project.add_paper(paper)
        return True

    # --------------------------------------
    # JSON SAVE
    # --------------------------------------

    def save_library(self, filename="research_library.json"):
        data = []

        for project in self.projects:
            project_data = {
                "project_name": project.project_name,
                "project_question": project.project_question,
                "papers": []
            }

            for paper in project.papers:
                project_data["papers"].append({
                    "title": paper.title,
                    "author": paper.author,
                    "year": paper.year,
                    "filename": paper.filename,
                    "file_hash": paper.file_hash,
                    "doi": paper.doi,
                    "journal_or_conference": paper.journal_or_conference,
                    "abstract": paper.abstract,
                    "publication_url": paper.publication_url,
                    "extracted_text": paper.extracted_text,
                    "pages": paper.pages
                })

            data.append(project_data)

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print("Library saved successfully!")

    # --------------------------------------
    # JSON LOAD
    # --------------------------------------

    def load_library(self, filename="research_library.json"):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Library data must be a list of projects.")

            loaded_projects = []

            for project_data in data:
                project = ResearchProject(
                    project_data["project_name"],
                    project_data["project_question"]
                )

                for paper_data in project_data.get("papers", []):
                    paper = ResearchPaper(
                        title=paper_data["title"],
                        author=paper_data["author"],
                        year=paper_data["year"],
                        doi=paper_data.get("doi", ""),
                        journal_or_conference=paper_data.get(
                            "journal_or_conference", ""
                        ),
                        abstract=paper_data.get("abstract", ""),
                        publication_url=paper_data.get("publication_url", ""),
                        filename=paper_data.get("filename", ""),
                        file_hash=paper_data.get("file_hash", ""),
                        extracted_text=paper_data.get("extracted_text", ""),
                        pages=paper_data.get("pages", [])
                    )

                    project.add_paper(paper)

                loaded_projects.append(project)

            self.projects = loaded_projects
            print("Library loaded successfully!")

        except FileNotFoundError:
            print("No saved library found. Starting a new library.")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"Could not load library: {error}")


# ==========================================
# INTERACTIVE COMMAND-LINE MENU
# ==========================================

def main():
    library = ResearchLibrary()
    library.load_library(str(LIBRARY_FILE))

    while True:
        print("\n========== RESEARCH INTELLIGENCE STUDIO ==========")
        print("1. Add Research Project")
        print("2. Add Research Paper")
        print("3. Display Projects")
        print("4. Display Papers")
        print("5. Search Paper by Title")
        print("6. Search Paper by Author")
        print("7. Search Paper by Year")
        print("8. Update Paper")
        print("9. Remove Paper")
        print("10. Check Duplicate Filename")
        print("11. Import PDF into Research Project")
        print("12. Import Multiple PDFs")
        print("13. Save Library")
        print("14. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            name = input("Project name: ").strip()
            question = input("Research question: ").strip()

            library.add_project(
                ResearchProject(name, question)
            )

        elif choice == "2":
            name = input("Enter project name: ").strip()
            project = library.find_project(name)

            if project:
                title = input("Paper title: ").strip()
                author = input("Paper author: ").strip()

                try:
                    year = int(input("Publication year: "))
                    filename = input("Filename (optional): ").strip()

                    paper = ResearchPaper(
                        title=title,
                        author=author,
                        year=year,
                        filename=filename
                    )

                    library.add_paper_to_project(name, paper)

                except ValueError:
                    print("Please enter a valid year.")

            else:
                print("Project not found.")

        elif choice == "3":
            library.display_projects()

        elif choice in ["4", "5", "6", "7", "8", "9"]:
            name = input("Enter project name: ").strip()
            project = library.find_project(name)

            if not project:
                print("Project not found.")
                continue

            if choice == "4":
                project.display_papers()

            elif choice == "5":
                title = input("Enter paper title: ")
                project.search_paper(title)

            elif choice == "6":
                author = input("Enter author name: ")
                project.search_by_author(author)

            elif choice == "7":
                try:
                    year = int(input("Enter publication year: "))
                    project.search_by_year(year)

                except ValueError:
                    print("Enter a valid year.")

            elif choice == "8":
                project.update_paper()

            elif choice == "9":
                project.remove_paper_by_index()

        elif choice == "10":
            filename = input("Enter filename: ")

            if library.check_duplicate_filename(filename):
                print("Duplicate filename detected!")
            else:
                print("No duplicate filename found.")

        elif choice == "11":
            project_name = input("Enter project name: ").strip()
            filepath = input("Enter PDF file path: ").strip().strip('"').strip("'")

            library.import_pdf_to_project(project_name, filepath)

        elif choice == "12":
            project_name = input("Enter project name: ").strip()
            folder_path = input("Enter folder path: ").strip().strip('"').strip("'")

            library.import_multiple_pdfs(project_name, folder_path)

        elif choice == "13":
            library.save_library(str(LIBRARY_FILE))

        elif choice == "14":
            library.save_library(str(LIBRARY_FILE))
            print("Thank you for using Research Intelligence Studio!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()