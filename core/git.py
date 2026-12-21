
import git


def get_repository(path="."):
    try:
        return git.Repo(path, search_parent_directories=True)
    except (git.InvalidGitRepositoryError, git.NoSuchPathError):
        return None


def get_git_info(repo):
    if repo is None:
        return None

    branch = (
        repo.active_branch.name
        if not repo.head.is_detached
        else "HEAD detached"
    )

    try:
        remote = repo.remotes.origin.url
    except (AttributeError, IndexError):
        remote = "Not configured"

    if repo.head.is_valid():
        commit = repo.head.commit
        last_commit = commit.hexsha[:7]
        message = commit.message.strip().splitlines()[0]
        author = str(commit.author)
        commit_count = sum(1 for _ in repo.iter_commits())
        staged = len(repo.index.diff("HEAD"))
    else:
        last_commit = "N/A"
        message = "No commits"
        author = "Unknown"
        commit_count = 0
        staged = 0

    return {
        "branch": branch,
        "remote": remote,
        "commit": last_commit,
        "message": message,
        "author": author,
        "commit_count": commit_count,
        "modified": repo.is_dirty(untracked_files=False),
        "untracked": len(repo.untracked_files),
        "staged": staged,
        "tags": len(list(repo.tags)),
        "remotes": [r.name for r in repo.remotes]
    }
