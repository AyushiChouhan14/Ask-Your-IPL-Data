# Ask Your Data (IPL)

Ask a plain-English question about IPL cricket and get an answer, a chart, and the SQL that produced it. A hand-checked set of questions measures how often that SQL is right.

**Status:** Phase 1 scaffold. The package layout, settings, lint, tests, and CI are in place. The data layer, text-to-SQL pipeline, full UI, and evaluation harness come in later phases.

## Setup

Python 3.11 is required.

```bash
make setup
cp .env.example .env
```

`make setup` creates `.venv`, installs the package with dev tools, and installs the pre-commit hooks.

Put a key in `.env` only for the provider you use. `LLM_PROVIDER` is `groq`, `gemini`, or `ollama`. Model ids change, so the comments in `.env.example` name the free-tier defaults as of December 2026 and the pages to re-check. Ollama is the local fallback when a cloud quota runs out.

```bash
make lint
make test
make run
```

`make run` opens a Streamlit screen that shows the configured provider. The question box arrives with the pipeline. `make eval` exits with a pointer to the evaluation phase until the golden set exists.

Download instructions for `matches.csv` and `deliveries.csv` are in [`data/README.md`](data/README.md). The raw CSVs stay out of git.

## Layout

```
app/streamlit_app.py          # Streamlit entrypoint
data/                         # raw CSVs (local) and processed Parquet
evaluation/run_eval.py        # golden-set harness entrypoint
src/ask_your_data/
  config.py                   # environment settings
  data_loader.py              # DuckDB loading
  schema.py                   # prompt-ready schema text
  logging_utils.py            # per-query JSONL log
  llm/                        # LiteLLM client and prompt templates
  pipeline/                   # guardrails, SQL, execution, charts
  examples/few_shot.json      # question → SQL examples
tests/
notebooks/
docs/
```

## License

MIT. The cricket data keeps the license of the dataset you download.
