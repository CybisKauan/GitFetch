# GITFETCH — USER GUIDE

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | GF-ENG-010 |
| Document Type | User Guide |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Platform | Windows |
| Status | Development Documentation |

---

## 1. Introduction

GitFetch is a terminal-based information tool designed to display Git repository details and system information in a clear, organized interface.

This guide explains the available execution modes and how to interpret their output.

## 2. Getting Started

Open a terminal inside the GitFetch directory.

Run:

```powershell
python main.py --help
```

This displays the available command-line options.

## 3. Execution Modes

GitFetch provides three initial modes.

### 3.1 Git Mode

Command:

```powershell
python main.py --mode git
```

Displays information about the current Git repository.

Expected information includes:

| Field | Description |
|---|---|
| Repository | Detected repository |
| Branch | Current branch |
| Commit | Latest commit identifier |
| Message | Latest commit message |
| Author | Latest commit author |
| Remote | Configured remote URL |
| Commits | Number of commits |
| Modified | Whether tracked files have changes |
| Untracked | Number of untracked files |
| Staged | Number of staged changes |
| Tags | Number of repository tags |

The information available depends on the repository's configuration and history.

### 3.2 System Mode

Command:

```powershell
python main.py --mode system
```

Displays information about the computer running GitFetch.

System information may include:

- Operating system.
- Processor.
- Memory.
- Python version.
- Available system metrics.

The displayed fields depend on the system and available dependencies.

### 3.3 Full Mode

Command:

```powershell
python main.py --mode full
```

Combines Git repository information and system information in one execution.

This mode is intended to provide a broader overview of the development environment.

## 4. Understanding Git Information

### Branch

Identifies the active Git branch.

A detached HEAD state indicates that the repository is currently pointing directly to a commit instead of an active branch.

### Commit

Displays the abbreviated identifier of the latest commit.

### Remote

Identifies the configured remote repository address.

A repository without a configured remote may display an unavailable status.

### Modified Files

Indicates whether tracked files contain uncommitted changes.

### Untracked Files

Counts files that Git has not started tracking.

### Staged Changes

Counts changes prepared for the next commit.

### Tags

Displays the number of tags registered in the repository.

## 5. Running GitFetch in Different Directories

GitFetch can detect a repository from its current directory or a parent directory.

Example:

```powershell
cd C:\Projects\MyRepository
python C:\Projects\GitFetch\main.py --mode git
```

If the current directory does not belong to a Git repository, repository information may be unavailable.

## 6. Common Usage Examples

Display only repository information:

```powershell
python main.py --mode git
```

Display only computer information:

```powershell
python main.py --mode system
```

Display both:

```powershell
python main.py --mode full
```

Display command help:

```powershell
python main.py --help
```

## 7. Limitations

The initial version does not provide:

- Interactive terminal sessions.
- Graphical Git history visualization.
- Continuous system monitoring.
- Automatic repository modifications.
- Cross-platform support beyond its officially supported release targets.

Future functionality is documented in `roadmap.md`.

## 8. Getting Help

For installation instructions, consult `installation.md`.

For architecture and implementation details, consult `architecture.md` and `system-design.md`.

For bug reports and feature requests, use the project's GitHub repository.

---

**END OF DOCUMENT**

GF-ENG-010 | GITFETCH ENGINEERING DIVISION