"""Test capability checker for model compatibility."""

import warnings
import pytest
from llmcontrol.schema.request import LLMRequest
from llmcontrol.schema.capabilities import CapabilitySet
from llmcontrol.resolver.capability_checker import CapabilityChecker
from llmcontrol.exceptions import CapabilityDroppedWarning, UnknownModelError
from llmcontrol.config import CATALOG


def test_capability_checker_all_supported():
    """Test when all requested capabilities are supported by model."""
    request = LLMRequest(
        intent="summarize",
        input="test",
        model="gpt-5.2",
        capabilities=CapabilitySet(json_output=True, reasoning=True, system_prompt=False)
    )

    checker = CapabilityChecker()
    plan = checker.check(request, CATALOG)

    assert plan.model_id == "gpt-5.2"
    assert len(plan.capabilities_dropped) == 0


def test_capability_checker_dropped_capability():
    """Test when a requested capability is not supported."""
    request = LLMRequest(
        intent="summarize",
        input="test",
        model="gpt-4.1",
        capabilities=CapabilitySet(reasoning=True, system_prompt=False)
    )

    checker = CapabilityChecker()

    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        plan = checker.check(request, CATALOG)

        # Should have warned about dropped reasoning capability
        assert len(w) == 1
        assert issubclass(w[0].category, CapabilityDroppedWarning)

    assert len(plan.capabilities_dropped) == 1
    assert plan.capabilities_dropped[0].capability == "reasoning"
    assert plan.capabilities_dropped[0].granted is False


def test_capability_checker_unknown_model():
    """Test that unknown model raises UnknownModelError."""
    request = LLMRequest(
        intent="summarize",
        input="test",
        model="gpt-999-unknown"
    )

    checker = CapabilityChecker()

    with pytest.raises(UnknownModelError):
        checker.check(request, CATALOG)


def test_capability_checker_multiple_capabilities_mixed():
    """Test checking multiple capabilities with some dropped."""
    request = LLMRequest(
        intent="summarize",
        input="test",
        model="gpt-4.1",
        capabilities=CapabilitySet(json_output=True, reasoning=True, system_prompt=False)
    )

    checker = CapabilityChecker()

    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        plan = checker.check(request, CATALOG)

        # Only reasoning should be dropped for gpt-4.1
        assert len(w) == 1
        assert w[0].category == CapabilityDroppedWarning

    assert len(plan.capabilities_dropped) == 1
    assert plan.capabilities_dropped[0].capability == "reasoning"
    assert plan.effective_capabilities["reasoning"] is False
    assert plan.effective_capabilities["json_output"] is True
    assert plan.effective_capabilities["system_prompt"] is False


def test_capability_checker_no_capabilities_requested():
    """Test when no special capabilities are requested."""
    request = LLMRequest(
        intent="summarize",
        input="test",
        model="gpt-4.1",
        capabilities=CapabilitySet(json_output=False, reasoning=False, system_prompt=False)
    )

    checker = CapabilityChecker()

    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        plan = checker.check(request, CATALOG)

        # No warnings if nothing requested
        assert len(w) == 0

    assert len(plan.capabilities_dropped) == 0
