"""A decayed memory is kept only while its rank stays at or above the floor."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['decaycurve']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import decaycurve

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, days, floor):
    value = decaycurve.rank(1.0, days, 10)
    if value < floor:
        return _refuse("faded")
    return _keep(directory, f"{value:.4f}")
