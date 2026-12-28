#!/usr/bin/env python3
"""Added by rqstudio.

Build a ready-to-review yt-dlp command from simple options, using
only the Python standard library.

Usage:
    python tools/ytdlp_command_builder.py URL [--audio-only]
        [--format CODE] [--output TEMPLATE] [--subs] [--list-formats]

This tool only prints the command; it never downloads anything.
Use yt-dlp only for media you have the right to save.
"""

import argparse
import shlex
import sys


def build_command(args: argparse.Namespace) -> list[str]:
    command = ["yt-dlp"]

    if args.list_formats:
        command.append("-F")
    elif args.audio_only:
        command += ["--extract-audio", "--audio-format", "mp3"]
    elif args.format:
        command += ["-f", args.format]

    if args.subs and not args.list_formats:
        command += ["--write-subs", "--sub-langs", "id,en"]

    if args.output and not args.list_formats:
        command += ["-o", args.output]

    command.append(args.url)
    return command


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print a yt-dlp command for media you may save."
    )
    parser.add_argument("url", help="Page URL of media you have the right to save")
    parser.add_argument(
        "--list-formats",
        action="store_true",
        help="Only list available formats (-F), download nothing",
    )
    parser.add_argument(
        "--audio-only",
        action="store_true",
        help="Extract audio as MP3 (requires FFmpeg)",
    )
    parser.add_argument(
        "--format",
        metavar="CODE",
        help="Format code from the -F list, for example 18",
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="TEMPLATE",
        help='Output name template, for example "%%(title)s.%%(ext)s"',
    )
    parser.add_argument(
        "--subs",
        action="store_true",
        help="Also save Indonesian/English subtitles when available",
    )
    args = parser.parse_args()

    if args.audio_only and args.format:
        parser.error("--audio-only and --format cannot be combined")

    print(shlex.join(build_command(args)))
    print(
        "# Reminder: only download media you have the right to save.",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
