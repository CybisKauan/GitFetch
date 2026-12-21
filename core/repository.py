from core.git import get_repository, get_git_info
from utils.system import get_system_info


def collect_data(mode="full"):
    data = {
        "mode": mode
    }

    if mode in ("git", "full"):
        repo = get_repository()

        if repo:
            data["git"] = get_git_info(repo)
        else:
            data["git"] = None

    if mode in ("system", "full"):
        data["system"] = get_system_info()

    return data