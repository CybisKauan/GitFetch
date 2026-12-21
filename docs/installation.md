# GITFETCH — INSTALLATION GUIDE

**CYBIS ENGINEERING STANDARD**

| Field | Value |
|---|---|
| Project | GitFetch |
| Document ID | GF-ENG-009 |
| Document Type | Installation Guide |
| Version | 1.0.0 |
| Author | Kauan Cybis |
| Platform | Windows |
| Status | Development Documentation |

---

## 1. Introduction

This document describes how to install, configure, and launch GitFetch.

The initial release targets Windows environments with Python 3 and Git installed.

## 2. System Requirements

Before installing GitFetch, ensure that the system meets the following requirements.

| Component | Requirement |
|---|---|
| Operating System | Windows 10 or Windows 11 |
| Python | Python 3 |
| Git | Installed and available in PATH |
| Internet | Required for initial dependency installation |
| Terminal | PowerShell, Windows Terminal, or CMD |

Linux and macOS support are planned for v2.0.0.

## 3. Installing Dependencies

### 3.1 Install Python

Download Python from the official website:

https://www.python.org/downloads/

During installation, enable:

`Add Python to PATH`

Verify the installation:

```powershell
python --version
```

### 3.2 Install Git

Download Git for Windows:

https://git-scm.com/downloads/win

Verify the installation:

```powershell
git --version
```

## 4. Downloading GitFetch

Clone the repository:

```powershell
git clone https://github.com/CybisKauan/GitFetch.git
```

Enter the project directory:

```powershell
cd GitFetch
```

## 5. Setting Up the Environment

It is recommended to use a Python virtual environment.

Create the environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

If using Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Install project dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 6. Launching GitFetch

GitFetch provides three initial execution modes.

### Git Mode

Displays repository information.

```powershell
python main.py --mode git
```

### System Mode

Displays system information.

```powershell
python main.py --mode system
```

### Full Mode

Displays Git and system information together.

```powershell
python main.py --mode full
```

## 7. Troubleshooting

### Python is not recognized

Verify that Python was added to PATH.

Restart the terminal after changing environment variables.

### Git is not recognized

Verify that Git is installed and available through PATH.

### Dependencies cannot be installed

Check the internet connection and confirm that the virtual environment is active.

### GitFetch cannot identify a repository

Ensure the terminal is running inside a valid Git repository or one of its subdirectories.

### Application fails to start

Check the Python version, installed dependencies, and terminal error output.

Report reproducible problems through the project's GitHub issue tracker.

## 8. Updating GitFetch

To retrieve the latest changes from the main branch:

```powershell
git pull origin main
```

If dependencies have changed, reinstall them:

```powershell
pip install -r requirements.txt
```

Review the project's release notes before updating production environments.

## 9. Uninstallation

Delete the cloned GitFetch directory.

If a virtual environment was created inside the project directory, it will be removed with it.

GitFetch does not require a separate system-wide uninstaller when used through this installation method.

## 10. Future Installation Support

Planned improvements include:

- Windows executable distribution.
- Simplified installation process.
- Linux installation instructions.
- macOS installation instructions.
- Automated dependency verification.
- Installation improvements for v2.0.0.

These features are planned and are not part of the initial installation process unless implemented separately.

---

**END OF DOCUMENT**

GF-ENG-009 | GITFETCH ENGINEERING DIVISION