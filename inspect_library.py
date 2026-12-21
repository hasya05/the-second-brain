
import json

with open("research_library.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("\n========== LIBRARY STRUCTURE ==========")

print("Data type:", type(data).__name__)

if isinstance(data, list):
    print("Number of projects:", len(data))

    if data:
        first_project = data[0]

        print("\nProject fields:")
        print(list(first_project.keys()))

        print("\nFirst project name:")
        print(first_project.get("project_name"))

        papers = first_project.get("papers", [])

        print("\nNumber of papers in first project:", len(papers))

        if papers:
            print("\nPaper fields:")
            print(list(papers[0].keys()))

elif isinstance(data, dict):
    print("Top-level keys:", list(data.keys()))
