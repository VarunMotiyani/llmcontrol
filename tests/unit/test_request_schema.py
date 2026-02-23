"""Test LLMRequest schema validation and creation."""

import pytest
from llmcontrol.schema.request import LLMRequest, IntentType
from llmcontrol.schema.constraints import Tone, Audience, Length, Format
from llmcontrol.exceptions import InputTooLargeError


def test_request_creation_minimal():
    """Test minimal valid request with only required fields."""
    req = LLMRequest(intent="summarize", input="Hello world")
    assert req.intent == "summarize"
    assert req.input == "Hello world"
    assert req.model == "auto"
    assert req.tone == Tone.NEUTRAL


def test_request_creation_full():
    """Test request with all optional fields specified."""
    req = LLMRequest(
        intent="explain",
        input="What is SARIMAX?",
        tone=Tone.PROFESSIONAL,
        audience=Audience.BEGINNER,
        length=Length.MEDIUM,
        output_format=Format.JSON,
        model="gpt-5.2"
    )
    assert req.tone == Tone.PROFESSIONAL
    assert req.output_format == Format.JSON
    assert req.model == "gpt-5.2"


def test_request_validate_empty_input():
    """Test validation fails on empty input."""
    with pytest.raises(ValueError):
        req = LLMRequest(intent="summarize", input="")
        req.validate()


def test_request_validate_input_too_large():
    """Test validation fails when input exceeds max_input_chars."""
    large_input = "x" * 50_000
    with pytest.raises(InputTooLargeError):
        req = LLMRequest(intent="summarize", input=large_input, max_input_chars=32_000)
        req.validate()


def test_request_validate_success():
    """Test validation passes for valid request."""
    req = LLMRequest(intent="summarize", input="Valid input here")
    req.validate()  # Should not raise
