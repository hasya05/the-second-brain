from pathlib import Path
import pymupdf  # PyMuPDF
from app.services.importer import extract_pdf

# 1. Ensure sample_data/ exists
sample_dir = Path(__file__).parent.parent / "sample_data"
sample_dir.mkdir(exist_ok=True)
test_pdf_path = sample_dir / "sample_paper.pdf"

# 2. Create a 2-page dummy PDF
doc = pymupdf.open()

page1 = doc.new_page()
page1.insert_text((50, 72), "AI-Based Early Detection of Cardiovascular Diseases\n\nAbstract\nThis paper explores XGBoost and CNN models for early heart disease prediction.")

page2 = doc.new_page()
page2.insert_text((50, 72), "Limitations\nThe dataset used was small and lacked population diversity.\n\nConclusion\nFurther multi-centre validation is required\n.\nDOI: 10.1000/xyz123")

doc.set_metadata({
    "title": "AI-Based Early Detection of Cardiovascular Diseases",
    "author": "A. Researcher"
})
doc.save(test_pdf_path)
doc.close()

print(f"Created dummy PDF at: {test_pdf_path}\n")

# 3. Test your extractor
result = extract_pdf(str(test_pdf_path))

print("--- EXTRACTION RESULT ---")
print("Title:", result["title"])
print("Author:", result["author"])
print("Page Count:", result["page_count"])
print("Page 1 Preview:", result["pages"][0]["text"][:80], "...")
print("Page 2 Preview:", result["pages"][1]["text"][:80], "...")
print("Extracted DOI:", result["doi"])
print("Extracted Abstract:", result["abstract"])
    
assert result["title"] == "AI-Based Early Detection of Cardiovascular Diseases"
assert result["author"] == "A. Researcher"
assert result["page_count"] == 2
assert "XGBoost" in result["pages"][0]["text"]
assert "multi-centre validation" in result["pages"][1]["text"]

print("All PDF extraction tests passed!")
