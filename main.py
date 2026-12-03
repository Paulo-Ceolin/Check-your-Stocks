import argparse
import sys

from tracker.cli import run


def main() -> None:
    parser = argparse.ArgumentParser(description="Crypto & Stock Portfolio Tracker")
    launch_mode = parser.add_mutually_exclusive_group()
    launch_mode.add_argument(
        "--cli",
        action="store_true",
        help="Run the terminal interface instead of the desktop widget",
    )
    launch_mode.add_argument("--gui", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.cli:
        run()
        return
    try:
        from ui.app import launch
    except ImportError as exc:
        print(
            "The desktop widget requires CustomTkinter and matplotlib. "
            "Install them with: python -m pip install -r requirements.txt"
        )
        print(f"Import detail: {exc}")
        sys.exit(1)
    launch()


if __name__ == "__main__":
    main()
