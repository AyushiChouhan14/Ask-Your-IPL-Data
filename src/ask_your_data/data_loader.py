"""Load cleaned IPL tables into an in-memory DuckDB database.

Phase 2 reads ``data/processed/matches.parquet`` and
``data/processed/deliveries.parquet`` and registers them as the ``matches``
and ``deliveries`` tables. Connections are read-only.
"""
