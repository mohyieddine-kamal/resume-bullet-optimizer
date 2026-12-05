import pytest

from optimizer import OptimizerError, build_prompt, clean_response, optimize_bullet


def test_build_prompt_contains_bullet_and_rules():
    prompt = build_prompt("  led a team of 4  ")
    assert "led a team of 4" in prompt
    assert "Never invent" in prompt


def test_clean_response_strips_markers_and_space():
    assert clean_response("  - Built a thing  ") == "Built a thing"
    assert clean_response("• Did X") == "Did X"
    assert clean_response("Plain text") == "Plain text"


def test_optimize_bullet_rejects_empty():
    with pytest.raises(OptimizerError):
        optimize_bullet("   ")


def test_optimize_bullet_needs_api_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(OptimizerError, match="GEMINI_API_KEY"):
        optimize_bullet("Managed the deployment pipeline")
