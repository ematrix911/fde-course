"""Run: uv run pytest challenges  (use CHALLENGE_SOLUTIONS=1 to test the solutions)."""
import importlib
import os

import pytest

pkg = "challenges.solutions" if os.environ.get("CHALLENGE_SOLUTIONS") else "challenges"


def load(name):
    return importlib.import_module(f"{pkg}.{name}")


def test_c1_get_key_reads_env(monkeypatch):
    c1 = load("c1_key")
    monkeypatch.setenv("MY_KEY", "abc")
    assert c1.get_key("MY_KEY") == "abc"


def test_c1_get_key_missing_is_clear_error(monkeypatch):
    c1 = load("c1_key")
    monkeypatch.delenv("MY_KEY", raising=False)
    with pytest.raises(RuntimeError, match="MY_KEY"):
        c1.get_key("MY_KEY")


def test_c2_prompt_contains_question_and_tone():
    c2 = load("c2_prompt")
    p = c2.build_prompt("What is an API?", "friendly")
    assert "What is an API?" in p and "friendly" in p


def test_c2_prompt_rejects_blank_question():
    c2 = load("c2_prompt")
    with pytest.raises(ValueError):
        c2.build_prompt("   ", "friendly")


def test_c3_clean_answer_trims_and_limits():
    c3 = load("c3_answer")
    assert c3.clean_answer("  hello  ") == "hello"
    assert c3.clean_answer("x" * 50, max_chars=10) == "x" * 9 + "…"
    assert c3.clean_answer(None) == "(no answer)"
