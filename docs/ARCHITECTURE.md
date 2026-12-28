# Architecture — `colab-postgres`

`colab-postgres` is a curated heritage Jupyter notebook repository demonstrating how to install PostgreSQL inside an ephemeral Google Colab environment and bulk-load **1 million rows** from Python (`Colab_PostgreSQL_Python.ipynb`), accompanied by step-by-step screenshots (`images/`) and an offline notebook-integrity test suite (`tests/test_notebook.py`).

## Repository Pipeline

```text
  Colab_PostgreSQL_Python.ipynb (nbformat >= 4)
        |
        +--> 1. Ephemeral PostgreSQL service initialization
        +--> 2. Schema creation & Python bulk-load (1M rows)
        +--> 3. Visual walkthrough screenshots (images/)
        |
        v
  Offline Verification: tests/test_notebook.py + examples/quickstart.py
```

## Artifact Inventory

| Path | Role | Offline Testable? |
| :--- | :--- | :---: |
| `Colab_PostgreSQL_Python.ipynb` | Main walkthrough notebook (1M-row Postgres bulk load) | Yes (`nbformat` JSON check) |
| `images/Google_Colab_Python_with_PostgreSQL.png` | Visual walkthrough header & flow | Static asset |
| `examples/quickstart.py` | Local notebook inspection script (no live DB required) | Yes |
| `tests/test_notebook.py` | Validates notebook JSON structure and SQL/Python driver presence | Yes |

## Design & Preservation Principles

1. **Offline Verifiability:** `examples/quickstart.py` and `tests/test_notebook.py` inspect the notebook JSON without spinning up a live PostgreSQL daemon.
2. **Ephemeral Scope:** The notebook targets learning and quick benchmarking inside Colab—not persistent production databases.
3. **Modern 2026 Pointers:** README and competitive research point users doing analytical workloads toward `DuckDB`, `Polars`, and `psycopg3 COPY`.

## Failure Modes & Effects Analysis (AIAG-VDA FMEA)

| ID | Failure Mode | Effect | S | O | D | AP | Mitigation |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| CP-01 | Ephemeral Colab instance resets | Loaded 1M rows lost | 7 | 5 | 2 | Med | Document non-production scope; use managed Postgres |
| CP-02 | Hardcoded credentials in notebook cell | Credential leak if pushed | 9 | 3 | 2 | High | Use env vars / ephemeral local auth only |
| CP-03 | Slow row-by-row `INSERT` loop | Notebook times out | 6 | 4 | 2 | Low | Use `COPY` protocol (`psycopg3` or `DuckDB`) |
| CP-04 | Broken notebook JSON schema | Fails to open in Colab/Jupyter | 6 | 2 | 2 | Low | Verified by `tests/test_notebook.py` |

## Operational Verification

```bash
# Inspect notebook offline (no PostgreSQL required)
python examples/quickstart.py

# Run offline integrity tests
pytest -q tests/test_notebook.py
```

## Explicit Non-Goals

- **Not a Production Database Deployment:** Do not use an in-notebook PostgreSQL daemon for persistent workloads.
- **Not a Modern OLAP Engine:** For in-process analytics over CSV/Parquet in Colab, use `DuckDB` or `Polars`.

## Related Documentation

- [README](../README.md)
- [Competitive Research](COMPETITIVE_RESEARCH.md)
- [Notebook](../Colab_PostgreSQL_Python.ipynb)
- [License](../LICENSE)

## Compatibility Summary

- Standard `nbformat >= 4` JSON compatible with Google Colab, JupyterLab, and VS Code notebooks.
- Offline validation runs in Python `3.10+` without a running PostgreSQL server.

## Bulk-Load Tuning Checklist

1. Drop secondary indexes and foreign-key constraints before bulk loading 1M+ rows, then recreate them afterward.
2. Prefer PostgreSQL `COPY` (`psycopg3` `cursor.copy()` or `DuckDB` `postgres_scanner`) over row-by-row `INSERT` loops.
3. Use `UNLOGGED` tables only for ephemeral/reproducible loads that do not require WAL durability.
4. Temporarily raise `maintenance_work_mem` when building large indexes immediately after ingestion.
5. Never commit real database DSNs, passwords, or service-account tokens inside notebook cells.
