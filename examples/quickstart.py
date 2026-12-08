"""Runnable offline quickstart for colab-postgres."""

import json
from pathlib import Path


def inspect_notebook(nb_path: str | Path) -> dict[str, int]:
    """Return cell counts from a Jupyter notebook JSON file."""
    data = json.loads(Path(nb_path).read_text(encoding="utf-8"))
    cells = data.get("cells", [])
    code_cells = sum(1 for c in cells if c.get("cell_type") == "code")
    md_cells = sum(1 for c in cells if c.get("cell_type") == "markdown")
    return {"total": len(cells), "code": code_cells, "markdown": md_cells}


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    stats = inspect_notebook(root / "Colab_PostgreSQL_Python.ipynb")
    print(f"Colab_PostgreSQL_Python.ipynb cells: {stats}")


if __name__ == "__main__":
    main()
