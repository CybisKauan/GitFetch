import git


def get_repository(path="."):
    try:
        return git.Repo(path, search_parent_directories=True)
    except git.InvalidGitRepositoryError:
        return None
    except git.NoSuchPathError:
        return None


def get_git_info(repo):
    if repo is None:
        return None

    branch = repo.active_branch.name if not repo.head.is_detached else "HEAD (detached)"

    try:
        remote = repo.remotes.origin.url
    except (AttributeError, IndexError):
        remote = "No remote"

    try:
        last_commit = repo.head.commit
        commit_message = last_commit.message.strip().splitlines()[0]
        commit_hash = last_commit.hexsha[:7]
    except (ValueError, TypeError):
        commit_message = "No commits"
        commit_hash = "N/A"

    return {
        "branch": branch,
        "remote": remote,
        "commit": commit_hash,
        "commit_message": commit_message,
        "is_dirty": repo.is_dirty(),
        "untracked_files": len(repo.untracked_files),
        "commit_count": sum(1 for _ in repo.iter_commits()) if not repo.bare else 0
    }