from pathlib import Path
import sys

required_files = [
    "index.html",
    "styles.css",
    "skills.html",
    "internships.html",
    "profile.html"
]

errors = []

print("Starting Student Portal Quality Check...")

for filename in required_files:
    file = Path(filename)

    if not file.exists():
        errors.append(f"Missing file: {filename}")
        continue

    content = file.read_text(encoding="utf-8")

    if not content.strip():
        errors.append(f"Empty file: {filename}")

    if "TODO" in content:
        errors.append(f"TODO found in: {filename}")

if errors:
    print("\nQUALITY CHECK FAILED")
    for error in errors:
        print("ERROR:", error)
    sys.exit(1)

print("\nQUALITY CHECK PASSED")
print("All required portal files exist and contain valid content.")