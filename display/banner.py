from rich.text import Text


def get_banner():
    banner = Text()

    banner.append("   _____ _ _   _____      _       _     \n", style="orange")
    banner.append("  / ____(_) | |  ___|    | |     | |    \n", style="orange")
    banner.append(" | |  __ _| |_| |__  __ _| |_ ___| |__  \n", style="orange")
    banner.append(" | | |_ | | __|  __|/ _` | __/ __| '_ \\ \n", style="orange")
    banner.append(" | |__| | | |_| |  | (_| | || (__| | | |\n", style="orange")
    banner.append("  \\_____|_|\\__|_|   \\__,_|\\__\\___|_| |_|\n", style="orange")

    return banner