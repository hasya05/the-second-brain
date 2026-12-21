
from pathlib import Path
import pymupdf
import re

def extract_doi(text):
    match = re.search(
        r'\b10\.\d{4,9}/[-._;()/:A-Z0-9]+',
        text,
        re.IGNORECASE
    )

    if match:
        return match.group().rstrip(".,;:")

    return ""


def extract_abstract(text):
    pattern = (
        r'(?is)\babstract\b\s*[:.]?\s*(.*?)\s*'
        r'(?=\bkeywords?\b|\bintroduction\b|\blimitations\b|\bconclusion\b|\breferences\b)'
    )

    match = re.search(pattern, text)

    if match:
        return match.group(1).strip()

    return ""


def extract_pdf(filepath: str) -> dict:
    path = Path(filepath)

    if not path.exists() or path.suffix.lower() != ".pdf":
        raise ValueError(f"Invalid PDF file: {filepath}")

    pages = []
    full_text = []

    with pymupdf.open(path) as doc:
        metadata = doc.metadata or {}

        for page_index, page in enumerate(doc):
            text = page.get_text("text").strip()

            pages.append({
                "page_number": page_index + 1,
                "text": text
            })

            full_text.append(text)

    # Extract metadata AFTER reading the PDF
    content = "\n\n".join(full_text)
    doi = extract_doi(content)
    abstract = extract_abstract(content)

    return {
        "filename": path.name,
        "file_type": "pdf",
        "title": metadata.get("title") or path.stem,
        "author": metadata.get("author") or "Unknown",
        "page_count": len(pages),
        "pages": pages,
        "content": content,
        "metadata": metadata,
        "doi": doi,     
        "abstract": abstract,
    }