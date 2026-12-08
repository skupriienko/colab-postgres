# Specification: `colab-postgres`

## Purpose
Provide a reproducible Google Colab + Python + PostgreSQL workflow (`Colab_PostgreSQL_Python.ipynb`) demonstrating bulk insertion of 1 million rows into PostgreSQL.

## Artifacts
- `Colab_PostgreSQL_Python.ipynb`: Jupyter notebook (`nbformat >= 4`) with setup, connection, and bulk-write steps.
- `images/`: Visual walkthrough screenshots.

## Invariants
1. Notebook file is valid `nbformat >= 4` JSON.
2. Offline tests validate notebook structure without requiring a live PostgreSQL server or Colab runtime.
