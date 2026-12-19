from pathlib import Path

import pytest

from backend.armenian_phrase_dataset import ArmenianPhraseDataset


def test_bundled_armenian_phrase_dataset_loads():
    dataset_path = (
        Path(__file__).resolve().parents[1]
        / "backend"
        / "data"
        / "armenian_phrase_dataset.csv"
    )

    dataset = ArmenianPhraseDataset(dataset_path)

    assert dataset.count == 1773
    assert dataset.sample(1)[0].text


def test_missing_bundled_dataset_fails(tmp_path):
    with pytest.raises(FileNotFoundError):
        ArmenianPhraseDataset(tmp_path / "missing.csv")
