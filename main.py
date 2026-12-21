import argparse

from config import APP_NAME, VERSION
from core.repository import collect_data
from display.renderer import render


def main():
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Git repository information in your terminal."
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["git", "system", "full"],
        default="full",
        help="Select display mode."
    )

    args = parser.parse_args()

    print(f"\n{APP_NAME} v{VERSION}\n")

    data = collect_data(args.mode)

    render(data)


if __name__ == "__main__":
    main()