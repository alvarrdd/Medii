from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ArmenianPhrase:
    sentence_id: str
    text: str
    emotion: str
    notes: str
    source: str


class ArmenianPhraseDataset:
    def __init__(self, csv_path: Path):
        self.csv_path = Path(csv_path)
        self._phrases: list[ArmenianPhrase] = []
        self.load()

    def load(self) -> None:
        if not self.csv_path.exists():
            raise FileNotFoundError(
                f"Bundled Armenian phrase dataset not found: {self.csv_path}"
            )

        phrases: list[ArmenianPhrase] = []
        with self.csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            required = {"sentence_id", "text", "emotion", "notes", "source"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError(
                    f"Invalid Armenian phrase dataset columns: {reader.fieldnames}"
                )

            for row in reader:
                text = (row.get("text") or "").strip()
                if text:
                    phrases.append(
                        ArmenianPhrase(
                            sentence_id=(row.get("sentence_id") or "").strip(),
                            text=text,
                            emotion=(row.get("emotion") or "").strip(),
                            notes=(row.get("notes") or "").strip(),
                            source=(row.get("source") or "").strip(),
                        )
                    )

        if not phrases:
            raise ValueError("Bundled Armenian phrase dataset is empty")
        self._phrases = phrases

    @property
    def count(self) -> int:
        return len(self._phrases)

    def sample(self, limit: int = 20) -> list[ArmenianPhrase]:
        return self._phrases[: max(0, limit)]
