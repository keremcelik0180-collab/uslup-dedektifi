"""Depo içi yollar. Varsayılanlar komut satırından değiştirilebilir (testler geçici dizin kullanır).

'yerel' paylaşımlı eserlerin ham ve işlenmiş metni data/yerel/ altındadır; bu dizin git dışıdır.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .metadata import Work

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = REPO_ROOT / "data"
REPORTS_DIR = REPO_ROOT / "reports"

_EXT = {"vikikaynak": "json", "elle": "txt", "pdf": "pdf"}


def _base(data_dir: Path, work: Work) -> Path:
    return data_dir / "yerel" if work.paylasim == "yerel" else data_dir


def raw_path(data_dir: Path, work: Work) -> Path:
    return _base(data_dir, work) / "raw" / work.kaynak / f"{work.eser_id}.{_EXT[work.kaynak]}"


def processed_path(data_dir: Path, work: Work) -> Path:
    return _base(data_dir, work) / "processed" / f"{work.eser_id}.txt"
