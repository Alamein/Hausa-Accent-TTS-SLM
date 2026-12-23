"""Command-line entry point for project data utilities."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from hausa_tts.data.manifest import ManifestValidationError, validate_manifest


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hausa-tts",
        description="Utilities for reproducible Hausa TTS research.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser(
        "validate-manifest",
        help="validate a CSV manifest and its audio references",
    )
    validate.add_argument("--manifest", type=Path, required=True)
    validate.add_argument(
        "--audio-root",
        type=Path,
        help="root for paths in the manifest (defaults to the manifest's parent)",
    )
    validate.add_argument(
        "--skip-audio-check",
        action="store_true",
        help="validate metadata and split policy without checking audio files",
    )
    validate.add_argument(
        "--allow-speaker-overlap",
        action="store_true",
        help="allow a speaker to occur in more than one split",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    if args.command == "validate-manifest":
        try:
            summary = validate_manifest(
                args.manifest,
                audio_root=args.audio_root,
                check_audio_paths=not args.skip_audio_check,
                allow_speaker_overlap=args.allow_speaker_overlap,
            )
        except (ManifestValidationError, OSError) as exc:
            print(f"Manifest validation failed: {exc}", file=sys.stderr)
            return 1
        print(f"Manifest valid: {summary.utterances} utterances")
        for split, count in sorted(summary.by_split.items()):
            print(f"  {split}: {count}")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
