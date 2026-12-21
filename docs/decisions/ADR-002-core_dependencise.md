# GITFETCH — ADR-002: CORE DEPENDENCIES

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | ADR-002 |
| Document Type | Architecture Decision Record |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Status | Accepted |
| Decision Date | December 2026 |

---

## 1. Context

GitFetch requires external libraries to provide Git integration, system information collection, and terminal presentation.

The selected dependencies must be reliable, compatible with Python 3, and appropriate for a lightweight command-line application.

## 2. Decision

The following libraries were selected for the initial GitFetch architecture:

| Dependency | Responsibility |
|---|---|
| GitPython | Repository inspection and Git metadata |
| Rich | Terminal formatting and presentation |
| psutil | System metrics and hardware information |
| argparse | Command-line argument parsing |

Python's standard library will be preferred whenever an external dependency is unnecessary.

## 3. Dependency Specifications

### 3.1 GitPython

**Purpose:** Git repository integration.

Responsibilities:

- Detect Git repositories.
- Identify the active branch.
- Retrieve commit information.
- Identify configured remotes.
- Inspect repository status.
- Retrieve repository tags.

GitPython provides a Python interface to Git operations.

### 3.2 Rich

**Purpose:** Terminal presentation.

Responsibilities:

- Structured terminal output.
- Tables and panels.
- Text formatting.
- Terminal colors.
- Readable information layouts.

Rich will be used by the display layer rather than the core Git collection logic.

### 3.3 psutil

**Purpose:** System information collection.

Responsibilities:

- CPU information and utilization.
- Memory information.
- System resource metrics.
- Additional supported operating system information.

The application must handle unavailable metrics without terminating unexpectedly.

### 3.4 argparse

**Purpose:** Command-line interface.

Responsibilities:

- Parse command-line arguments.
- Define available execution modes.
- Display command help.
- Validate supported arguments.

As part of Python's standard library, argparse does not require a separate package installation.

## 4. Dependency Management

All external runtime dependencies must be declared in:

```text
requirements.txt
```

Example:

```text
GitPython
rich
psutil
```

Dependencies must be installed through the Python package manager.

```bash
pip install -r requirements.txt
```

Version constraints should be introduced when compatibility requirements are established and tested.

## 5. Alternatives Considered

### Git CLI

Direct Git command execution through Python's subprocess module could replace GitPython.

However, GitPython provides a structured interface that simplifies repository inspection.

### Native Terminal Output

Python's built-in terminal output could replace Rich.

However, Rich provides a more flexible presentation layer.

### Platform-Specific System APIs

Operating system APIs could provide system metrics directly.

However, psutil offers a more consistent interface across supported platforms.

## 6. Consequences

### Positive Consequences

- Clear separation of responsibilities.
- Reduced implementation complexity.
- Established Python ecosystem.
- Easier maintenance.
- Potential for cross-platform compatibility.

### Negative Consequences

- External dependency maintenance.
- Package compatibility requirements.
- Additional installation requirements.

## 7. Dependency Principles

GitFetch must follow these principles:

1. Avoid unnecessary dependencies.
2. Keep dependencies updated when appropriate.
3. Prefer established and maintained libraries.
4. Separate third-party integrations from application logic.
5. Document changes to the dependency stack.
6. Review dependency security before releases.

## 8. Final Decision

GitPython, Rich, and psutil are accepted as the initial external runtime dependencies.

argparse is accepted as the standard command-line argument parser.

Changes to these dependencies must preserve the responsibilities defined in this document or be documented through a new architecture decision.

---

**END OF DECISION RECORD**

ADR-002 | GITFETCH ENGINEERING DIVISION