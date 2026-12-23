"""Validation for the project's CSV speech manifest."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

REQUIRED_COLUMNS = (
    "utterance_id",
    "audio_path",
    "text",
    "speaker_id",
    "variety",
    "split",
)
ALLOWED_SPLITS = frozenset({"train", "validation", "test"})


class ManifestValidationError(ValueError):
    """Raised when a manifest is malformed or violates the split policy."""


@dataclass(frozen=True)
class ManifestSummary:
    utterances: int
    by_split: dict[str, int]


def validate_manifest(
    manifest_path: Path,
    *,
    audio_root: Path | None = None,
    check_audio_paths: bool = True,
    allow_speaker_overlap: bool = False,
) -> ManifestSummary:
    """Validate metadata, safe audio references, and speaker split isolation."""
    manifest_path = Path(manifest_path)
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Manifest does not exist: {manifest_path}")

    root = Path(audio_root) if audio_root is not None else manifest_path.parent
    root = root.resolve()
    errors: list[str] = []
    utterance_ids: set[str] = set()
    speaker_splits: dict[str, set[str]] = {}
    by_split = {split: 0 for split in sorted(ALLOWED_SPLITS)}

    try:
        with manifest_path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            headers = reader.fieldnames or []
            missing = [column for column in REQUIRED_COLUMNS if column not in headers]
            if missing:
                raise ManifestValidationError(
                    "Missing required columns: " + ", ".join(missing)
                )
            duplicate_headers = sorted(
                {header for header in headers if headers.count(header) > 1}
            )
            if duplicate_headers:
                raise ManifestValidationError(
                    "Duplicate column names: " + ", ".join(duplicate_headers)
                )

            utterances = 0
            for line_number, row in enumerate(reader, start=2):
                if None in row:
                    errors.append(f"line {line_number}: more values than header columns")
                    continue
                utterances += 1
                missing_values = [
                    column
                    for column in REQUIRED_COLUMNS
                    if not (row.get(column) or "").strip()
                ]
                if missing_values:
                    errors.append(
                        f"line {line_number}: blank required values: "
                        + ", ".join(missing_values)
                    )
                    continue

                utterance_id = row["utterance_id"].strip()
                speaker_id = row["speaker_id"].strip()
                split = row["split"].strip()
                audio_path = row["audio_path"].strip()

                if utterance_id in utterance_ids:
                    errors.append(f"line {line_number}: duplicate utterance_id {utterance_id!r}")
                utterance_ids.add(utterance_id)

                if split not in ALLOWED_SPLITS:
                    errors.append(
                        f"line {line_number}: invalid split {split!r}; "
                        f"expected one of {', '.join(sorted(ALLOWED_SPLITS))}"
                    )
                else:
                    by_split[split] += 1

                speaker_splits.setdefault(speaker_id, set()).add(split)

                if check_audio_paths:
                    candidate = (root / Path(audio_path)).resolve()
                    if not candidate.is_relative_to(root):
                        errors.append(
                            f"line {line_number}: audio_path escapes audio root: {audio_path!r}"
                        )
                    elif not candidate.is_file():
                        errors.append(
                            f"line {line_number}: audio file does not exist: {audio_path!r}"
                        )
    except UnicodeDecodeError as exc:
        raise ManifestValidationError("Manifest must be UTF-8 encoded") from exc
    except csv.Error as exc:
        raise ManifestValidationError(f"Invalid CSV: {exc}") from exc

    if utterances == 0:
        errors.append("manifest contains no utterance rows")
    if not allow_speaker_overlap:
        for speaker_id, splits in sorted(speaker_splits.items()):
            if len(splits) > 1:
                errors.append(
                    f"speaker {speaker_id!r} occurs in multiple splits: "
                    + ", ".join(sorted(splits))
                )

    if errors:
        raise ManifestValidationError("\n".join(errors))
    return ManifestSummary(utterances=utterances, by_split=by_split)
