# GitFetch

<p align="center">
  <strong>Git Repository Intelligence Tool</strong>
  <br>
  Explore your Git repository and system information directly from your terminal.
</p>

<p align="center">
  <a href="https://github.com/CybisKauan/GitFetch/blob/Brasil/README.md">
    <img src="https://img.shields.io/badge/🇧🇷_Português-Brasil-009739?style=for-the-badge" alt="Português Brasileiro">
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-FF6B35?style=for-the-badge">
  <img src="https://img.shields.io/badge/python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white">
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge">
</p>

---

## About

**GitFetch** is a lightweight command-line application designed to display useful information about Git repositories and the system where it is running.

Inspired by terminal information tools such as Neofetch, GitFetch brings a repository-oriented approach to the terminal, presenting information about branches, commits, remotes, repository status, and system specifications.

The project aims to provide developers with a quick and organized overview of their development environment without requiring a graphical interface or heavy dependencies.

### Current Platform Support

<kbd>Windows</kbd>

GitFetch 1.0.0 currently targets Windows environments.

Support for additional operating systems is planned for future releases.

---

## Features

### Git Repository Information

- Current active branch.
- Configured remote repository URL.
- Latest commit hash.
- Latest commit message.
- Commit author.
- Total commit count.
- Modified tracked files status.
- Number of untracked files.
- Number of staged changes.
- Repository tags.
- Configured remotes.

### System Information

- Operating system and version.
- Username and hostname.
- CPU information.
- CPU core count.
- System architecture.
- Python version.
- RAM usage.
- Disk usage.

### Display Modes

GitFetch provides three execution modes.

**Git Mode**

Displays Git repository information.

```powershell
python main.py --mode git
```

**System Mode**

Displays system specifications.

```powershell
python main.py --mode system
```

**Full Mode**

Combines Git repository and system information.

```powershell
python main.py --mode full
```

---

## Architecture

GitFetch follows a modular architecture that separates repository processing, system information collection, configuration, and terminal rendering.

This separation makes the project easier to maintain, expand, and debug.

### Project Structure

```text
GitFetch/
│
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
└── utils/
    ├── __init__.py
    └── system.py
```

### Directory Responsibilities

#### Root

**`main.py`**

Application entry point.

Responsible for:
- Initializing the application.
- Processing command-line arguments.
- Selecting the execution mode.
- Starting the data collection process.
- Calling the terminal renderer.

**`config.py`**

Central configuration module.

Stores application metadata and default configuration values.

**`requirements.txt`**

Contains the external Python dependencies required by the project.

#### Core

The `core/` directory contains the main application logic.

**`git.py`**

Responsible for Git repository interaction through GitPython.

It handles repository detection, branches, remotes, commits, and repository status.

**`repository.py`**

Acts as the data collection coordinator.

It determines which information should be collected according to the selected execution mode.

#### Display

The `display/` directory handles terminal presentation.

**`banner.py`**

Contains the GitFetch ASCII logo.

**`colors.py`**

Defines the terminal color theme and Rich Console instance.

**`renderer.py`**

Transforms collected information into readable terminal output using Rich components.

#### Utils

The `utils/` directory contains supporting utilities.

**`system.py`**

Collects operating system and hardware information using Python and psutil.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| GitPython | Git repository integration |
| Rich | Terminal interface and formatting |
| psutil | System resource information |
| argparse | Command-line argument processing |

### Why Python?

Python provides a simple and maintainable development environment while allowing GitFetch to interact with Git repositories and operating system information through established libraries.

---

## Installation

### Requirements

- Windows.
- Python 3 installed.
- Git installed and available in PATH.

### 1. Clone the repository

```powershell
git clone https://github.com/CybisKauan/GitFetch.git
```

### 2. Enter the project directory

```powershell
cd GitFetch
```

### 3. Create a virtual environment

```powershell
python -m venv .venv
```

### 4. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Run GitFetch

```powershell
python main.py --mode full
```

---

## Usage

GitFetch searches for a Git repository from the current working directory and its parent directories.

You can execute it from inside a Git repository:

```powershell
cd C:\path\to\your-project
python C:\path\to\GitFetch\main.py --mode git
```

Use `--help` to see available command-line options:

```powershell
python main.py --help
```

---

## Supporting the Developer

GitFetch is an independent open-source project developed by **Kauan Cybis**.

Maintaining and improving an open-source project takes time, research, and development effort.

If GitFetch is useful to you, consider supporting its development.

Every contribution helps with:

- Continued development.
- Bug fixes and improvements.
- New features.
- Testing and compatibility.
- Future releases.
### Financial Support

Help support the development of GitFetch!

GitFetch is an independent open-source project. Financial contributions help maintain the project, improve existing features, and support future development.

#### Developer Support Goal

**Initial goal: R$ 100,00**

<p align="center">
  <a href="YOUR_PIX_OR_DONATION_LINK">
    <img src="https://progress-bar.dev/0/?width=500&title=Developer%20Support&suffix=%20%2F%20R%24100" alt="Developer Support Progress">
  </a>
</p>

<p align="center">
  **R$ 0,00 / R$ 100,00**
  <br>
  <sub>Current funding progress</sub>
</p>

<p align="center">
  <a href="YOUR_PIX_OR_DONATION_LINK">
    <img src="https://img.shields.io/badge/💛_Support_the_Developer-Donate-FF6B35?style=for-the-badge" alt="Support the Developer">
  </a>
</p>

Every contribution, regardless of its size, is appreciated.

**Where does the support go?**

- Project development and maintenance.
- Bug fixes and improvements.
- New features and functionality.
- Testing and compatibility.
- Future GitFetch releases.

*The progress bar is manually updated and does not automatically verify donations. Financial contributions are entirely voluntary. GitFetch remains free to use.*

---

## Contributing

Contributions are welcome!

If you want to improve GitFetch, fix a bug, or introduce a new feature:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test your implementation.
5. Submit a Pull Request.

Example:

```powershell
git switch -c feature/my-feature
git add .
git commit -m "feat: add my feature"
git push origin feature/my-feature
```

---

## Development Roadmap

Future improvements planned for GitFetch:

- [ ] Interactive mode selector.
- [ ] Detailed commit history visualization.
- [ ] Individual file status inspection.
- [ ] Local and remote branch comparison.
- [ ] Ahead and behind commit detection.
- [ ] Improved terminal layout.
- [ ] Configuration customization.
- [ ] Additional Git statistics.
- [ ] Linux support.
- [ ] Additional platform support.
- [ ] Automatic donation progress integration.

---

## License

GitFetch is distributed under the MIT License.

See the `LICENSE` file for more information.

---

## Developer

**Kauan Cybis**

Creator and maintainer of GitFetch.

<p align="center">
  <strong>GitFetch — Understand your repository at a glance.</strong>
</p>