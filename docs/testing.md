# GITFETCH — TESTING STANDARD

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | GF-ENG-008 |
| Document Type | Testing Specification |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Platform | Windows |
| Status | Development Standard |

---

## 1. Purpose

This document defines the testing standards for GitFetch.

Its purpose is to ensure that every feature behaves as expected, existing functionality remains stable, and future changes do not introduce regressions.

Testing is required before merging changes into the main branch and before publishing a release.

## 2. Testing Principles

All tests must follow these principles:

- **Reliability:** Tests must produce consistent results.
- **Isolation:** Tests must not depend on unrelated external repositories.
- **Reproducibility:** Test scenarios must be repeatable.
- **Safety:** Tests must not modify the developer's actual repositories.
- **Coverage:** Core functionality and critical edge cases must be tested.
- **Maintainability:** Tests must remain understandable and easy to update.

## 3. Testing Environment

### 3.1 Current Platform

The initial release targets:

- Windows 10 and Windows 11.
- Python 3.
- Git installed and accessible through the terminal.

### 3.2 Future Platform Support

Linux and macOS compatibility testing will be introduced as part of the planned v2.0.0 cross-platform release.

Support must not be considered complete until the application has been tested on each target platform.

## 4. Test Categories

### 4.1 Unit Tests

Unit tests validate individual functions independently.

Primary targets include:

- Git repository detection.
- Branch identification.
- Commit information retrieval.
- Remote detection.
- Repository status detection.
- System information collection.
- Data formatting and rendering.

### 4.2 Integration Tests

Integration tests validate interactions between GitFetch components.

Examples:

- Repository detection followed by Git information collection.
- Data collection followed by terminal rendering.
- Argument parsing followed by the selected execution mode.

### 4.3 Manual Tests

Manual tests validate the actual application through the terminal.

The following commands should be checked:

```bash
python main.py --mode git
python main.py --mode system
python main.py --mode full
```

Verify that each mode displays the correct information and exits without unexpected errors.

### 4.4 Regression Tests

Regression tests ensure that previously corrected problems do not return.

Every significant bug fix should include a test scenario that reproduces the original problem whenever practical.

### 4.5 Compatibility Tests

Compatibility tests validate behavior across supported Python versions and operating systems.

Additional platform tests will be required before expanding official support.

## 5. Git Test Scenarios

The Git integration must be tested against isolated repositories representing different conditions.

| Scenario | Expected Result |
|---|---|
| Valid repository | Repository information is collected |
| Directory outside Git | No repository is reported |
| Repository without commits | Empty history is handled safely |
| Detached HEAD | Detached state is identified |
| Repository without remote | Remote is reported as unavailable |
| Modified files | Working tree changes are detected |
| Untracked files | Untracked file count is correct |
| Staged files | Staged changes are detected |
| Repository with tags | Tag count is correct |

Tests must account for repositories with different histories and configurations.

## 6. System Information Tests

System information collection must be validated independently.

Verify:

- Operating system identification.
- Processor information.
- Memory information.
- Python version.
- Available system metrics.
- Handling of unavailable system information.

Missing or unsupported information must not cause the entire application to crash.

## 7. Test Data and Isolation

Tests must use temporary directories and dedicated test repositories.

Requirements:

- Never use the developer's active project repository as a writable test environment.
- Do not modify existing user commits.
- Do not change global Git configuration.
- Clean up temporary files after execution.
- Avoid relying on internet access for ordinary unit tests.

Test fixtures should be reproducible and isolated from the user's environment.

## 8. Recommended Test Framework

Python's built-in `unittest` framework is sufficient for the initial testing structure.

It provides:

- Test cases.
- Assertions.
- Test discovery.
- Setup and teardown methods.
- Temporary test environments.

If the project adopts an external testing framework, its dependency must be documented and maintained separately from runtime requirements.

## 9. Running Tests

The recommended test directory is:

```text
tests/
├── __init__.py
├── test_git.py
├── test_repository.py
├── test_system.py
└── test_display.py
```

Run the complete test suite with:

```bash
python -m unittest discover -s tests
```

Run an individual test module with:

```bash
python -m unittest tests.test_git
```

The test structure may evolve as the application grows.

## 10. Quality Requirements

Before merging a change into `main`, contributors must verify:

1. The application starts successfully.
2. Relevant automated tests pass.
3. The affected CLI modes work correctly.
4. No existing functionality has been unintentionally broken.
5. Documentation reflects any changed behavior.

A change must not be considered validated solely because it runs successfully once.

## 11. Release Testing

Before publishing a release:

- Execute the complete test suite.
- Perform manual CLI validation.
- Verify dependency installation.
- Confirm that documented commands work.
- Review known limitations.
- Validate the release on every officially supported platform.

Unresolved critical bugs must be addressed before release publication.

## 12. Future Testing Improvements

Future development may introduce:

- Automated CI testing through GitHub Actions.
- Cross-platform test matrices.
- Code coverage reporting.
- Performance benchmarks.
- Automated release validation.
- Interactive mode testing for v3.0.0.

These improvements are planned and must not be treated as existing functionality until implemented.

---

**END OF DOCUMENT**

GF-ENG-008 | GITFETCH ENGINEERING DIVISION