from rich.panel import Panel
from rich.table import Table

from display.colors import console
from display.banner import get_banner


def render_git_info(data):
    console.print(get_banner())

    if not data["valid"]:
        console.print(
            Panel(data["message"], border_style="error")
        )
        return

    info = data["info"]

    table = Table(
        title="Repository Information",
        border_style="orange"
    )

    table.add_column("Property", style="secondary")
    table.add_column("Value", style="primary")

    table.add_row("Branch", info["branch"])
    table.add_row("Remote", info["remote"])
    table.add_row("Last Commit", info["commit"])
    table.add_row("Message", info["commit_message"])
    table.add_row("Commit Count", str(info["commit_count"]))
    table.add_row("Modified", "Yes" if info["is_dirty"] else "No")
    table.add_row("Untracked Files", str(info["untracked_files"]))

    console.print(
        Panel(table, border_style="orange")
    )