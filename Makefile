.PHONY: setup run eval test lint format

PYTHON ?= python3.11
VENV := .venv
BIN := $(VENV)/bin

setup:
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -e ".[dev]"
	$(BIN)/pre-commit install

run:
	$(BIN)/streamlit run app/streamlit_app.py

eval:
	$(BIN)/python -m evaluation.run_eval

test:
	$(BIN)/pytest

lint:
	$(BIN)/ruff check .
	$(BIN)/ruff format --check .

format:
	$(BIN)/ruff check --fix .
	$(BIN)/ruff format .
