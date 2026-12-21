from rich.text import Text


def get_banner():
    banner = Text()

    banner.append("   _____ _ _   _____      _       _     \n", "orange")
    banner.append("  / ____(_) | |  ___|    | |     | |    \n", "orange")
    banner.append(" | |  __ _| |_| |__  __ _| |_ ___| |__  \n", "orange")
    banner.append(" | | |_ | | __|  __|/ _` | __/ __| '_ \\\n", "orange")
    banner.append(" | |__| | | |_| |  | (_| | || (__| | | |\n", "orange")
    banner.append("  \\_____|_|\\__|_|   \\__,_|\\__\\___|_| |_|\n", "orange")

    return banner