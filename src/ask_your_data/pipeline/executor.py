"""Run validated SQL on read-only DuckDB.

Phase 4 returns a pandas DataFrame, or raises if the engine errors or the
query exceeds its timeout.
"""
