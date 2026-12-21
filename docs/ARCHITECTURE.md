# GITFETCH — SYSTEM ARCHITECTURE

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | GF-ENG-001 |
| Document Type | Architecture Specification |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Platform | Windows |
| Status | Initial Specification |

---

## 1. Overview

GitFetch is a command-line utility designed to provide detailed information about Git repositories and the host operating system.

Inspired by system information tools such as Neofetch, GitFetch combines repository intelligence and system diagnostics into a unified terminal experience.

The project is designed with modularity, extensibility, and cross-platform compatibility in mind.

## 2. Engineering Objectives

The primary engineering objectives are:

- Provide clear and structured Git repository information.
- Collect relevant operating system and hardware information.
- Maintain a modular and maintainable codebase.
- Deliver a consistent terminal interface.
- Support future platform expansion.
- Minimize unnecessary dependencies and resource consumption.

## 3. System Architecture

GitFetch follows a modular architecture divided into independent functional components.

### 3.1 Project Structure

```text
GitFetch/
├── main.py
├── config.py
├── requirements.txt
│
├── core/
│   ├── __init__.py
│   ├── git.py
│   └── repository.py
│
├── display/
│   ├── __init__.py
│   ├── banner.py
│   ├── colors.py
│   └── renderer.py
│
├── utils/
│   ├── __init__.py
│   └── system.py
│
├── docs/
└── tests/
```

## 4. Component Responsibilities

### 4.1 Application Entry Point

**File:** `main.py`

Responsible for:
- Initializing the application.
- Processing command-line arguments.
- Coordinating information collection.
- Passing collected data to the presentation layer.

### 4.2 Core

**Directory:** `core/`

Responsible for Git-related operations.

- `git.py`: Git repository information collection.
- `repository.py`: Repository identification and handling.

### 4.3 Display

**Directory:** `display/`

Responsible for terminal presentation.

- `banner.py`: Application branding and banner.
- `colors.py`: Terminal color definitions.
- `renderer.py`: Structured information rendering.

### 4.4 Utilities

**Directory:** `utils/`

Responsible for supporting operations.

- `system.py`: Operating system and hardware information collection.

### 4.5 Configuration

**File:** `config.py`

Responsible for centralized application configuration, including display settings and default behavior.

## 5. Operational Modes

GitFetch provides three operational modes:

| Mode | Responsibility |
|---|---|
| `git` | Displays repository information. |
| `system` | Displays system information. |
| `full` | Displays both repository and system information. |

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Primary programming language |
| GitPython | Git repository integration |
| Rich | Terminal rendering |
| psutil | System resource information |
| argparse | Command-line argument processing |

## 7. Platform Strategy

### Current Release — 1.0.0

The initial release targets Windows.

### Future Release — 2.0.0

Planned compatibility expansion:

- Windows
- Linux
- macOS

Platform-specific operations must be isolated to ensure consistent behavior across supported environments.

## 8. Architectural Principles

GitFetch development follows these principles:

1. **Modularity:** Each component must have a clearly defined responsibility.
2. **Maintainability:** Code should remain understandable and easy to modify.
3. **Extensibility:** New capabilities should not require unnecessary changes to existing components.
4. **Efficiency:** Resource consumption should remain appropriate for a lightweight CLI utility.
5. **Consistency:** Terminal output should follow a unified visual standard.
6. **Reliability:** Errors must be handled without unexpected application termination.

## 9. Future Architecture

The architecture is expected to evolve alongside the project roadmap.

- **2.0.0:** Cross-platform system integration.
- **2.1.0:** Brazilian edition and localized experience.
- **3.0.0:** Persistent interactive terminal interface, dashboard, Git graph, system monitor, themes, update checker, and quick commands.

These capabilities are planned and are not part of the current architecture implementation.

## 10. Document Control

This document defines the initial architectural direction of GitFetch.

Changes to the architecture must be reflected in this specification whenever they materially affect component responsibilities, system structure, or integration behavior.

**END OF DOCUMENT**

`GF-ENG-001 | GITFETCH ENGINEERING DIVISION`