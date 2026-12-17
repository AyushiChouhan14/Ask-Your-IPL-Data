"""Turn a natural-language question into SQL.

Phase 4 builds a prompt from the schema, a few example questions, and the
user question. The model must return JSON with ``sql``, ``chart_type``, and
``explanation``.
"""
