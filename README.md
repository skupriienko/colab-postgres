# colab-postgres

![Google_Colab_Python_with_PostgreSQL](images/Google_Colab_Python_with_PostgreSQL.png)

**`colab-postgres`** is a curated, lightweight Python heritage repository preserved with modern 2026 packaging and verification guidance.

## The Problem: Slow PostgreSQL Setup & Bulk Load in Colab

Setting up a local PostgreSQL instance and bulk-loading 1 million rows from Google Colab often stalls on service initialization, connection strings, and slow row-by-row `INSERT` loops. `colab-postgres` provides a tested Colab notebook (`Colab_PostgreSQL_Python.ipynb`) showing how to spin up PostgreSQL and write 1 million rows efficiently from Python.

## Quickstart

Inspect the notebook structure locally without needing a live database:

```bash
python examples/quickstart.py
```

Or open [Colab_PostgreSQL_Python.ipynb](Colab_PostgreSQL_Python.ipynb) in Google Colab / JupyterLab.

## Technical Architecture & Specialist Reference

- **Notebook (`Colab_PostgreSQL_Python.ipynb`)**: `nbformat >= 4` Jupyter notebook covering PostgreSQL service setup, schema creation, and bulk Python-to-PostgreSQL ingestion.
- **Visual Walkthrough (`images/`)**: Step-by-step screenshots of the Colab execution flow.
- **Offline Validation (`tests/test_notebook.py`)**: Verifies notebook JSON integrity and SQL/Python driver presence without requiring a running database.

## Competitive Comparison Matrix

| Workflow | `colab-postgres` | `psycopg3 COPY` + `Polars` | `DuckDB` (in-process) | `SQLite` |
| :--- | :---: | :---: | :---: | :---: |
| 1M-row Postgres bulk-load demo | Yes (Colab) | Yes (~1.5–3s) | Yes (postgres ext) | OLTP only |
| Requires Postgres daemon | Yes (ephemeral) | Yes | No (serverless) | No (embedded) |
| Columnar OLAP analytics | No | Via Polars | Yes | No |
| Offline JSON notebook test | Yes (`test_notebook.py`) | Custom | Custom | Custom |

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

## When NOT to Use

- Do not use an ephemeral in-notebook PostgreSQL instance for persistent production workloads; use a managed PostgreSQL database instead.
- Do not hardcode production database credentials inside notebook cells.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

See [LICENSE](LICENSE).
