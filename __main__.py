"""Command-line interface for CreatorFlow AI."""

import argparse
from pathlib import Path
from . import __version__
from .planner import build_plan


def main():
    parser = argparse.ArgumentParser(
        prog="creatorflow",
        description="Create a structured YouTube content plan in Markdown.",
    )
    parser.add_argument("topic", help="The video topic or working idea.")
    parser.add_argument("--audience", default="curious general viewers",
                        help="Who the video is for.")
    parser.add_argument("--niche", default="general education",
                        help="Channel niche or subject area.")
    parser.add_argument("--length", type=int, default=6,
                        help="Target video length in minutes (1-60).")
    parser.add_argument("--output", help="Optional Markdown output file.")
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    args = parser.parse_args()

    if not 1 <= args.length <= 60:
        parser.error("--length must be between 1 and 60 minutes.")

    markdown = build_plan(
        topic=args.topic,
        audience=args.audience,
        niche=args.niche,
        length_minutes=args.length,
    )

    if args.output:
        destination = Path(args.output)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(markdown, encoding="utf-8")
        print(f"Content plan saved to: {destination}")
    else:
        print(markdown)


if __name__ == "__main__":
    main()
