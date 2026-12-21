from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns

from display.colors import console
from display.banner import get_banner


def render_git(info):
    if info is None:
        console.print("[error]No Git repository detected.[/error]")
        return

    table = Table(title="Repository", border_style="orange")
    table.add_column("Property", style="secondary")
    table.add_column("Value", style="primary")

    rows = [
        ("Branch", info["branch"]),
        ("Remote", info["remote"]),
        ("Last Commit", info["commit"]),
        ("Message", info["message"]),
        ("Author", info["author"]),
        ("Total Commits", str(info["commit_count"])),
        ("Modified", str(info["modified"])),
        ("Untracked", str(info["untracked"])),
        ("Staged", str(info["staged"])),
        ("Tags", str(info["tags"])),
        ("Remotes", ", ".join(info["remotes"]) or "None")
    ]

    for key, value in rows:
        table.add_row(key, value)

    console.print(Panel(table, border_style="orange"))


def render_system(info):
    table = Table(title="System", border_style="orange")
    table.add_column("Property", style="secondary")
    table.add_column("Value", style="primary")

    rows = [
        ("User", info["user"]),
        ("Hostname", info["hostname"]),
        ("Operating System", f'{info["os"]} {info["os_version"]}'),
        ("Architecture", info["architecture"]),
        ("Python", info["python"]),
        ("CPU", info["cpu"]),
        ("CPU Cores", str(info["cpu_cores"])),
        ("RAM", f'{info["ram_used"]}/{info["ram_total"]} GB'),
        ("Disk", f'{info["disk_used"]}/{info["disk_total"]} GB')
    ]

    for key, value in rows:
        table.add_row(key, value)

    console.print(Panel(table, border_style="orange"))


def render(data):
    console.print(get_banner())
    console.print(
        "[secondary]Git repository intelligence tool[/secondary]\n"
    )

    if "git" in data:
        render_git(data["git"])

    if "system" in data:
        render_system(data["system"])