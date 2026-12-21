# GITFETCH — CONTRIBUTION GUIDELINES

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | GF-ENG-004 |
| Document Type | Contribution Guidelines |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Platform | Windows |
| Status | Initial Specification |

---

## 1. Purpose

This document defines the contribution process for GitFetch.

It establishes guidelines for developers who wish to report issues, suggest improvements, submit code, or contribute to project documentation.

All contributions should respect the project's architecture, development standards, and long-term objectives.

## 2. Ways to Contribute

Contributions may include:

- Bug reports.
- Feature suggestions.
- Code improvements.
- Performance optimizations.
- Documentation improvements.
- Test coverage expansion.
- Platform compatibility improvements.

## 3. Before Contributing

Before starting work:

1. Check existing issues and Pull Requests.
2. Verify that the proposed change aligns with the project roadmap.
3. Avoid duplicating existing work.
4. Discuss major architectural changes before implementation.

## 4. Development Process

### 4.1 Fork the Repository

Create a fork of the official GitFetch repository.

```bash
git clone https://github.com/YOUR_USERNAME/GitFetch.git
cd GitFetch
```

### 4.2 Create a Development Branch

Use descriptive branch names.

Examples:

```bash
git switch -c feature/new-feature
git switch -c fix/repository-detection
git switch -c docs/update-documentation
```

### 4.3 Implement Changes

Contributions should:

- Follow the existing architecture.
- Maintain code readability.
- Avoid unnecessary dependencies.
- Include appropriate error handling.
- Update documentation when necessary.

### 4.4 Validate Changes

Before submitting a Pull Request:

- Run the application.
- Test the modified functionality.
- Check for regressions.
- Review the Git diff.
- Confirm that no temporary files or secrets are included.

## 5. Commit Standards

GitFetch uses Conventional Commits.

Accepted prefixes:

- `feat:` — New functionality.
- `fix:` — Bug fixes.
- `docs:` — Documentation.
- `refactor:` — Code restructuring.
- `test:` — Tests.
- `chore:` — Maintenance.
- `perf:` — Performance improvements.

Example:

```bash
git commit -m "feat: add Linux system detection"
```

## 6. Pull Request Requirements

Every Pull Request should contain:

1. A clear title.
2. A description of the proposed changes.
3. The reason for the modification.
4. Relevant testing information.
5. Screenshots or terminal output when useful.

Pull Requests should remain focused on a specific objective.

Unrelated changes should be submitted separately.

## 7. Code Review

Contributions may be reviewed for:

- Architectural consistency.
- Code quality.
- Correctness.
- Performance.
- Security.
- Documentation accuracy.
- Compatibility with supported platforms.

Changes may require modifications before approval.

## 8. Reporting Issues

When reporting a bug, include:

- Operating system.
- Python version.
- GitFetch version.
- Relevant command.
- Expected behavior.
- Actual behavior.
- Error output, when available.

Do not include passwords, API keys, access tokens, or other sensitive information.

## 9. Community Standards

All contributors are expected to:

- Communicate respectfully.
- Provide constructive feedback.
- Respect different experience levels.
- Keep technical discussions focused.
- Follow the project's contribution requirements.

## 10. Maintainer Authority

The project maintainer is responsible for:

- Reviewing contributions.
- Approving or rejecting Pull Requests.
- Maintaining project direction.
- Managing releases.
- Preserving architectural consistency.

Submitting a contribution does not guarantee its acceptance.

## 11. Final Notes

Contributions are essential to the evolution of GitFetch.

Every accepted improvement should strengthen the project's reliability, usability, and engineering quality.

**END OF DOCUMENT**

`GF-ENG-004 | GITFETCH ENGINEERING DIVISION`