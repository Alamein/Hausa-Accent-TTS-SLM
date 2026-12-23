import csv
import tempfile
import unittest
from pathlib import Path

from hausa_tts.data.manifest import ManifestValidationError, validate_manifest

COLUMNS = [
    "utterance_id",
    "audio_path",
    "text",
    "speaker_id",
    "variety",
    "split",
]


class ManifestValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.manifest = self.root / "manifest.csv"

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def write_rows(self, rows: list[dict[str, str]]) -> None:
        with self.manifest.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def row(**overrides: str) -> dict[str, str]:
        values = {
            "utterance_id": "utt-1",
            "audio_path": "audio/utt-1.wav",
            "text": "Ina kwana?",
            "speaker_id": "spk-1",
            "variety": "self-reported-unspecified",
            "split": "train",
        }
        values.update(overrides)
        return values

    def test_valid_manifest_and_existing_audio(self) -> None:
        audio = self.root / "audio" / "utt-1.wav"
        audio.parent.mkdir()
        audio.write_bytes(b"test placeholder")
        self.write_rows([self.row()])

        result = validate_manifest(self.manifest, audio_root=self.root)

        self.assertEqual(result.utterances, 1)
        self.assertEqual(result.by_split["train"], 1)

    def test_speaker_overlap_is_rejected_by_default(self) -> None:
        self.write_rows(
            [
                self.row(utterance_id="utt-1", split="train"),
                self.row(utterance_id="utt-2", split="test"),
            ]
        )

        with self.assertRaisesRegex(ManifestValidationError, "multiple splits"):
            validate_manifest(self.manifest, check_audio_paths=False)

    def test_speaker_overlap_can_be_explicitly_allowed(self) -> None:
        self.write_rows(
            [
                self.row(utterance_id="utt-1", split="train"),
                self.row(utterance_id="utt-2", split="test"),
            ]
        )

        result = validate_manifest(
            self.manifest,
            check_audio_paths=False,
            allow_speaker_overlap=True,
        )

        self.assertEqual(result.by_split["test"], 1)

    def test_audio_path_cannot_escape_root(self) -> None:
        self.write_rows([self.row(audio_path="../outside.wav")])

        with self.assertRaisesRegex(ManifestValidationError, "escapes audio root"):
            validate_manifest(self.manifest)

    def test_duplicate_utterance_ids_are_rejected(self) -> None:
        self.write_rows([self.row(), self.row()])

        with self.assertRaisesRegex(ManifestValidationError, "duplicate utterance_id"):
            validate_manifest(self.manifest, check_audio_paths=False)

    def test_unknown_split_is_rejected(self) -> None:
        self.write_rows([self.row(split="dev")])

        with self.assertRaisesRegex(ManifestValidationError, "invalid split"):
            validate_manifest(self.manifest, check_audio_paths=False)


if __name__ == "__main__":
    unittest.main()
