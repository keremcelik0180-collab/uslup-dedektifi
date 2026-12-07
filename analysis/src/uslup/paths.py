"""Depo içi yollar. Varsayılanlar komut satırından değiştirilebilir (testler geçici dizin kullanır)."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = REPO_ROOT / "data"
REPORTS_DIR = REPO_ROOT / "reports"
