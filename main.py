from config import APP_NAME, VERSION
from core.repository import collect_repository_data
from display.renderer import render_git_info
from display.colors import console


def main():
    console.print(
        f"[orange]{APP_NAME}[/orange] [secondary]v{VERSION}[/secondary]\n"
    )

    data = collect_repository_data()

    render_git_info(data)


if __name__ == "__main__":
    main()