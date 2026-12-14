from pathlib import Path
import sys


required = [
    "index.html",
    "styles.css",
    "skills.html",
    "internships.html",
    "profile.html",
]
pending_marker = "TO" + "DO"

missing = [name for name in required if not Path(name).is_file()]

if missing:
    print("Quality check failed. Missing:", ", ".join(missing))
    sys.exit(1)

for name in required:
    content = Path(name).read_text(encoding="utf-8")

    if not content.strip():
        print(f"Quality check failed: {name} is empty")
        sys.exit(1)

    if pending_marker in content:
        print(f"Quality check failed: remove the pending marker from {name}")
        sys.exit(1)

print("Quality check passed: all portal pages exist and contain content.")
