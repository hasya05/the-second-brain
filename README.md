# Research library CLI

The CLI stores research projects and paper metadata in a JSON file. Run commands
from the repository root with Python:

```text
python backend/app/main.py --data research_library.json project add --name "Climate study" --description "Regional impacts"
python backend/app/main.py --data research_library.json paper add --title "A changing climate" --author "A. Researcher" --year 2024 --category climate --project "Climate study" --file papers/climate.pdf
python backend/app/main.py --data research_library.json paper search --author Researcher --year 2024
python backend/app/main.py --data research_library.json project list
python backend/app/main.py --data research_library.json paper list
```

`--data` may be omitted to use `research_library.json` in the current directory.
Paper search accepts any combination of title, author, and year; title and author
are case-insensitive substring matches. `paper add` can store metadata without a
file. When a file is supplied, its filename and SHA-256 hash are stored, and
papers with a duplicate filename or file hash are rejected.
