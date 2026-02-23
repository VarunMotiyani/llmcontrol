"""Test response schema dataclasses."""

from datetime import datetime
from llmcontrol.schema.response import CapabilityDecision, ExecutionTrace, LLMResponse


def test_capability_decision_creation():
    """Test CapabilityDecision creation with valid data."""
    decision = CapabilityDecision(
        capability="json_output",
        requested=True,
        granted=False,
        reason="Model does not support json_output"
    )
    assert decision.capability == "json_output"
    assert decision.requested is True
    assert decision.granted is False
    assert decision.reason == "Model does not support json_output"


def test_execution_trace_creation():
    """Test ExecutionTrace creation with all fields."""
    trace = ExecutionTrace(
        provider="openai",
        model="gpt-5.2",
        effective_params={"max_tokens": 1024},
        capabilities_used=["system_prompt"],
        capabilities_dropped=[],
        latency_ms=123.45,
        estimated_cost_usd=0.0012,
        prompt_tokens=100,
        completion_tokens=50
    )
    assert trace.provider == "openai"
    assert trace.model == "gpt-5.2"
    assert trace.latency_ms == 123.45
    assert isinstance(trace.timestamp, datetime)


def test_execution_trace_timestamp_default():
    """Test ExecutionTrace timestamp defaults to current UTC time."""
    trace = ExecutionTrace(
        provider="openai",
        model="gpt-5.2",
        effective_params={},
        capabilities_used=[],
        capabilities_dropped=[],
        latency_ms=100.0,
        estimated_cost_usd=0.001,
        prompt_tokens=50,
        completion_tokens=25
    )
    # Verify timestamp is reasonably close to now
    now = datetime.utcnow()
    assert (now - trace.timestamp).total_seconds() < 1


def test_llm_response_creation():
    """Test LLMResponse creation with minimal fields."""
    trace = ExecutionTrace(
        provider="openai",
        model="gpt-5.2",
        effective_params={},
        capabilities_used=[],
        capabilities_dropped=[],
        latency_ms=100.0,
        estimated_cost_usd=0.001,
        prompt_tokens=50,
        completion_tokens=25
    )
    response = LLMResponse(text="Test response", trace=trace)
    assert response.text == "Test response"
    assert response.trace.model == "gpt-5.2"
    assert response.raw is None


def test_llm_response_with_raw():
    """Test LLMResponse with optional raw field."""
    trace = ExecutionTrace(
        provider="openai",
        model="gpt-5.2",
        effective_params={},
        capabilities_used=[],
        capabilities_dropped=[],
        latency_ms=100.0,
        estimated_cost_usd=0.001,
        prompt_tokens=50,
        completion_tokens=25
    )
    raw_response = {"choices": [{"message": {"content": "Test"}}]}
    response = LLMResponse(text="Test response", trace=trace, raw=raw_response)
    assert response.raw == raw_response
    assert response.raw["choices"][0]["message"]["content"] == "Test"
