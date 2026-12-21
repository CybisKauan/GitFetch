from core.git import get_repository, get_git_info


def collect_repository_data(path="."):
    repo = get_repository(path)

    if repo is None:
        return {
            "valid": False,
            "message": "Not inside a Git repository."
        }

    return {
        "valid": True,
        "info": get_git_info(repo)
    }