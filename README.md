# Student Skill and Internship Portal

## 1. Project Overview

The **Student Skill and Internship Portal** is a simple web-based project designed to provide students with information about skills, internships and profile management.

The project demonstrates basic frontend development along with collaborative GitHub workflows, code quality checks and Continuous Integration (CI).

## 2. Objectives

- Create a simple student portal website.
- Organize information about student skills and internships.
- Provide separate pages for home, skills, internships and profiles.
- Practice collaborative development using Git and GitHub.
- Implement a pre-commit hook to prevent invalid commits.
- Automate quality checks using GitHub Actions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Creating web page structure |
| CSS3 | Styling and page layout |
| Python 3 | Automated quality checking |
| Git | Version control |
| GitHub | Repository hosting and collaboration |
| GitHub Actions | Continuous Integration |
| Pre-commit Hook | Checking files before committing |

## 4. Project Structure

```text
Student-Skill-Internship-Portal/
│
├── index.html
├── skills.html
├── internships.html
├── profile.html
├── styles.css
│
├── scripts/
│   └── quality_check.py
│
├── .githooks/
│   └── pre-commit
│
└── .github/
    └── workflows/
        └── ci.yml
```

## 5. Main Modules

### Home Page
Provides the main entry point to the student portal and navigation to other sections.

### Skills Page
Provides a dedicated page for student skills and related information.

### Internships Page
Provides a dedicated section for internship-related information.

### Profile Page
Provides a separate page for student profile information.

## 6. Quality Assurance

### Pre-commit Hook

A Git pre-commit hook is configured to check files before allowing a commit.

It performs the following checks:

- Prevents empty HTML and CSS files from being committed.
- Detects the presence of TODO text in checked files.
- Blocks the commit when a quality issue is detected.
- Allows the commit when the checks pass.

### Python Quality Checker

The file `scripts/quality_check.py` checks whether the required project files exist and contain valid content.

It also checks for empty files and TODO text.

## 7. Continuous Integration – GitHub Actions

GitHub Actions is used to automate project quality checks.

The CI workflow:

1. Runs when code is pushed to the repository.
2. Runs when a Pull Request targets the main branch.
3. Checks out the repository.
4. Sets up Python.
5. Executes the Python quality-check script.
6. Reports whether the quality check passed or failed.

This helps identify errors before changes are accepted into the main branch.

## 8. GitHub Collaboration Workflow

The project follows a collaborative Git workflow involving four team members.

- Each member works on a separate feature branch.
- Members commit and push their changes.
- Pull Requests are created to merge changes into the main branch.
- Other team members review the Pull Requests.
- Review comments are addressed before merging.
- Approved changes are merged into the main branch.

### Team Contributions

| Team Member | Responsibility |
|---|---|
| Harsha | Home Page, shared CSS and quality checks |
| Varun | Skills Page |
| Karthik | Internships Page |
| Sharath | Profile Page |

## 9. How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/harshavardhanrj230407-cmyk/Git-Mini-Project.git
```

2. Open the project folder:

```bash
cd Git-Mini-Project
```

3. Open `index.html` in a web browser.

No additional web server is required for the basic static website.

## 10. Running the Quality Check

Make sure Python 3 is installed.

Run:

```bash
python scripts/quality_check.py
```

The script checks the required files and displays whether the quality validation passed or failed.

## 11. Enabling the Pre-commit Hook

Run
