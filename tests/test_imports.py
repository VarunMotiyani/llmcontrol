"""Test that all public APIs can be imported."""

def test_public_api_imports():
    """Verify all public APIs are importable from llmcontrol."""
    from llmcontrol import (
        generate,
        IntentType,
        LLMRequest,
        LLMResponse,
        ExecutionTrace,
        LLMControlError,
    )
    assert callable(generate)
    assert hasattr(IntentType, '__members__')
