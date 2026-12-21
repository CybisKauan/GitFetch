# GITFETCH — DEVELOPMENT GUIDE

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | GF-ENG-003 |
| Document Type | Development Guide |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Platform | Windows |
| Status | Initial Specification |

---

## 1. Purpose

This document establishes the development standards, environment requirements, coding conventions, and contribution workflow for GitFetch.

All development activities should follow these guidelines to maintain consistency, reliability, and long-term maintainability.

## 2. Development Environment

### 2.1 Requirements

The development environment requires:

- Python 3.
- Git.
- pip.
- A compatible terminal.
- A code editor or IDE.

### 2.2 Supported Development Platform

The initial development and release environment is Windows.

Linux and macOS development support is planned for version 2.0.0.

## 3. Repository Setup

Clone the repository:

```bash
git clone https://github.com/CybisKauan/GitFetch.git
cd GitFetch
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Activate it on Git Bash:

```bash
source .venv/Scripts/activate
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

## 4. Development Workflow

GitFetch development follows a branch-based workflow.

### 4.1 Branch Strategy

| Branch | Responsibility |
|---|---|
| `main` | Stable project code. |
| `Git-core` | Core Git functionality development. |
| `feature/*` | New functionality. |
| `fix/*` | Bug fixes. |
| `docs/*` | Documentation changes. |

Branches should be created for isolated changes and integrated into `main` after review and validation.

### 4.2 Commit Convention

GitFetch uses conventional commit messages.

| Prefix | Purpose |
|---|---|
| `feat:` | New functionality. |
| `fix:` | Bug correction. |
| `docs:` | Documentation changes. |
| `refactor:` | Internal code restructuring. |
| `test:` | Test additions or modifications. |
| `chore:` | Maintenance and configuration. |
| `perf:` | Performance improvements. |

Examples:

```bash
git commit -m "feat: add repository information collector"
git commit -m "fix: handle repositories without commits"
git commit -m "docs: update architecture specification"
```

## 5. Coding Standards

All contributions should follow these principles:

### 5.1 Readability

- Use descriptive variable and function names.
- Keep functions focused on a single responsibility.
- Avoid unnecessary complexity.
- Prefer explicit behavior over implicit assumptions.

### 5.2 Modularity

- Keep Git operations inside `core/`.
- Keep terminal presentation inside `display/`.
- Keep system utilities inside `utils/`.
- Keep application coordination inside `main.py`.

### 5.3 Error Handling

- Handle expected exceptions explicitly.
- Provide meaningful error messages.
- Avoid silently ignoring unexpected failures.
- Do not expose sensitive configuration values.

### 5.4 Dependencies

- Add dependencies only when necessary.
- Keep `requirements.txt` synchronized with project requirements.
- Avoid unnecessary external packages.

## 6. Testing Requirements

Before submitting changes:

1. Verify that the application starts correctly.
2. Test the affected operational mode.
3. Check expected error conditions.
4. Confirm that existing functionality remains operational.
5. Review the final Git diff.

Changes affecting multiple components should receive additional integration testing.

## 7. Documentation Requirements

Every significant architectural or functional change should include corresponding documentation updates.

Documentation must:

- Reflect actual implementation.
- Identify planned features separately from implemented features.
- Use consistent technical terminology.
- Be maintained alongside the relevant code changes.

## 8. Release Preparation

Before publishing a release:

- Verify application functionality.
- Run relevant tests.
- Review dependencies.
- Update `CHANGELOG.md`.
- Update version references.
- Create an annotated Git tag.
- Publish the corresponding GitHub Release.

## 9. Engineering Principles

GitFetch development prioritizes:

- Consistency.
- Maintainability.
- Reliability.
- Minimal dependencies.
- Clear architecture.
- Controlled changes.

## 10. Document Control

This document establishes the development standards for GitFetch.

Development procedures may evolve as the project expands to additional platforms and introduces new architectural capabilities.

**END OF DOCUMENT**

`GF-ENG-003 | GITFETCH ENGINEERING DIVISION`