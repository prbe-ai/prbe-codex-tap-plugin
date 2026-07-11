"""Regression coverage for the production Probe API origin."""

from tap import config


def test_default_api_base_url_uses_live_knowledge_origin(monkeypatch) -> None:
    monkeypatch.delenv("PRBE_API_BASE_URL", raising=False)

    assert config.api_base_url() == "https://api.knowledge.prbe.ai"


def test_api_base_url_override_strips_trailing_slashes(monkeypatch) -> None:
    monkeypatch.setenv("PRBE_API_BASE_URL", "https://probe.example///")

    assert config.api_base_url() == "https://probe.example"


def test_retired_api_base_url_override_migrates_to_live_origin(monkeypatch) -> None:
    monkeypatch.setenv("PRBE_API_BASE_URL", "https://api.prbe.ai/")

    assert config.api_base_url() == "https://api.knowledge.prbe.ai"
