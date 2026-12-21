# GITFETCH — ADR-001: PROGRAMMING LANGUAGE

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | ADR-001 |
| Document Type | Architecture Decision Record |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Status | Accepted |
| Decision Date | December 2026 |

---

## 1. Context

GitFetch requires a programming language capable of interacting with Git repositories, collecting system information, processing command-line arguments, and presenting structured terminal output.

The language must support efficient development, maintainability, and future cross-platform compatibility.

## 2. Decision

**Python 3** was selected as the primary programming language for GitFetch.

Python will be responsible for the application's core logic, data collection, command-line interface, and integration between internal components.

## 3. Reasons for Selection

The decision was based on the following factors:

### 3.1 Development Efficiency

Python provides a straightforward syntax and allows features to be implemented without unnecessary complexity.

### 3.2 Git Integration

Python provides libraries such as GitPython, which simplify repository inspection and Git metadata collection.

### 3.3 System Integration

Libraries such as psutil provide access to system metrics, including processor and memory information.

### 3.4 Terminal Interface

Libraries such as Rich provide tools for creating structured terminal output, tables, colors, and formatted information.

### 3.5 Cross-Platform Potential

Python supports Windows, Linux, and macOS, making it suitable for the planned expansion in v2.0.0.

## 4. Technology Stack

The initial implementation uses the following technologies:

| Technology | Responsibility |
|---|---|
| Python 3 | Primary programming language |
| GitPython | Git repository integration |
| Rich | Terminal presentation |
| psutil | System information |
| argparse | Command-line argument processing |

## 5. Alternatives Considered

### C++

Provides high performance and low-level system access, but would introduce additional implementation complexity for the initial project scope.

### Rust

Offers memory safety and excellent performance, but would require a different development approach and ecosystem.

### JavaScript / Node.js

Provides a strong ecosystem for command-line applications, but Python offers a more direct fit for the project's initial system-information and Git integration requirements.

## 6. Consequences

### Positive Consequences

- Faster initial development.
- Access to established libraries.
- Readable and maintainable source code.
- Suitable for the planned operating systems.
- Simplified integration between components.

### Negative Consequences

- Runtime dependency on Python.
- Performance may be lower than compiled alternatives in intensive workloads.
- External dependencies require maintenance.

## 7. Future Considerations

The language choice may be reviewed if future requirements introduce significant performance or distribution constraints.

However, replacing Python is not part of the current roadmap.

## 8. Final Decision

Python 3 is accepted as the primary language for GitFetch.

All initial application components will follow this decision unless a future architecture decision explicitly changes it.

---

**END OF DECISION RECORD**

ADR-001 | GITFETCH ENGINEERING DIVISION