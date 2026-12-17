"""Check LLM-written SQL before it runs.

Phase 4 uses sqlglot to allow a single ``SELECT`` or ``WITH`` statement,
restrict tables to ``matches`` and ``deliveries``, reject DDL and DML, and
append ``LIMIT 1000`` when the query has no limit.
"""
