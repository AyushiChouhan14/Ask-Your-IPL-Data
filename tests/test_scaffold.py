"""The package layout imports, and the placeholder entrypoints stay honest."""

from __future__ import annotations

import importlib
import json
from pathlib import Path

import pytest

from ask_your_data import __version__
from evaluation import run_eval

_MODULES = (
    "ask_your_data",
    "ask_your_data.config",
    "ask_your_data.data_loader",
    "ask_your_data.schema",
    "ask_your_data.logging_utils",
    "ask_your_data.llm",
    "ask_your_data.llm.client",
    "ask_your_data.llm.prompts",
    "ask_your_data.pipeline",
    "ask_your_data.pipeline.guardrails",
    "ask_your_data.pipeline.generator",
    "ask_your_data.pipeline.validator",
    "ask_your_data.pipeline.executor",
    "ask_your_data.pipeline.repair",
    "ask_your_data.pipeline.presenter",
    "evaluation",
    "evaluation.run_eval",
)


@pytest.mark.parametrize("module_name", _MODULES)
def test_module_imports(module_name: str) -> None:
    importlib.import_module(module_name)


def test_package_version() -> None:
    assert __version__ == "0.1.0"


def test_few_shot_file_is_a_list() -> None:
    path = (
        Path(__file__).resolve().parents[1] / "src" / "ask_your_data" / "examples" / "few_shot.json"
    )
    assert json.loads(path.read_text(encoding="utf-8")) == []


def test_eval_entrypoint_is_pending() -> None:
    with pytest.raises(SystemExit, match="Phase 6"):
        run_eval.main()
