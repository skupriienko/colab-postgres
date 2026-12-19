"""Offline unit tests for colab-postgres notebook structure."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_notebook_is_valid_nbformat_json() -> None:
    nb_path = ROOT / "Colab_PostgreSQL_Python.ipynb"
    data = json.loads(nb_path.read_text(encoding="utf-8"))
    assert "cells" in data and len(data["cells"]) > 0
    assert data.get("nbformat", 0) >= 4
    code_sources = "\n".join(
        "".join(c.get("source", []))
        for c in data["cells"]
        if c.get("cell_type") == "code"
    )
    assert (
        "psycopg2" in code_sources
        or "sqlalchemy" in code_sources
        or "CREATE" in code_sources.upper()
    )
