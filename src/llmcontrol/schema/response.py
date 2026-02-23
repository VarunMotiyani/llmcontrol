"""Canonical response schema for LLM operations."""

from dataclasses import dataclass, field
from typing import Any
from datetime import datetime


@dataclass
class CapabilityDecision:
    """
    Record of a capability request and its resolution for a specific model.

    When a user requests a capability (e.g., json_output=True) but the selected
    model doesn't support it, a CapabilityDecision is created to document:
    - What capability was requested
    - Whether it was granted
    - Why it was or wasn't granted

    This decision is included in ExecutionTrace.capabilities_dropped for full
    observability. Users can inspect these to understand what their request
    actually executed with.

    Attributes:
        capability: Name of the capability (e.g., "json_output", "reasoning").
        requested: Whether the user requested this capability.
        granted: Whether the model actually supports it.
        reason: Explanation of the decision (e.g., "Model gpt-4.1 does not support reasoning").

    Example:
        >>> decision = CapabilityDecision(
        ...     capability="reasoning",
        ...     requested=True,
        ...     granted=False,
        ...     reason="Model 'gpt-4.1' does not support 'reasoning'"
        ... )
        >>> print(f"{decision.capability}: {decision.reason}")
        reasoning: Model 'gpt-4.1' does not support 'reasoning'
    """
    capability: str
    requested: bool
    granted: bool
    reason: str


@dataclass
class ExecutionTrace:
    """
    Complete execution metadata and observability data for an LLM call.

    Every LLMResponse includes an ExecutionTrace containing:
    - Which model and provider actually handled the request
    - What parameters were sent to the provider
    - Which capabilities were used vs dropped
    - Performance metrics (latency, token counts)
    - Cost estimation

    Users should inspect the trace to understand what actually executed,
    especially when using model="auto" or when capabilities are requested.

    Attributes:
        provider: Provider name (e.g., "openai").
        model: Model ID that handled the request (e.g., "gpt-5.2").
        effective_params: Exact parameters sent to the provider SDK.
        capabilities_used: List of capabilities that were actually enabled.
        capabilities_dropped: List of CapabilityDecision objects for unsupported capabilities.
        latency_ms: Milliseconds from request send to response receive.
        estimated_cost_usd: Estimated USD cost based on token counts and model pricing.
        prompt_tokens: Number of input tokens consumed.
        completion_tokens: Number of output tokens generated.
        timestamp: UTC timestamp when the request completed. Defaults to datetime.utcnow().

    Example:
        >>> response = generate(intent="summarize", input="...", model="gpt-5.2")
        >>> print(f"Model: {response.trace.model}")
        >>> print(f"Latency: {response.trace.latency_ms:.1f}ms")
        >>> print(f"Cost: ${response.trace.estimated_cost_usd:.5f}")
        >>> for dropped in response.trace.capabilities_dropped:
        ...     print(f"Dropped {dropped.capability}: {dropped.reason}")
    """
    provider: str
    model: str
    effective_params: dict[str, Any]
    capabilities_used: list[str]
    capabilities_dropped: list[CapabilityDecision]
    latency_ms: float
    estimated_cost_usd: float
    prompt_tokens: int
    completion_tokens: int
    timestamp: datetime = field(default_factory=datetime.utcnow)


@dataclass
class LLMResponse:
    """
    Canonical response returned by generate().

    This is the user-facing contract: every LLM call returns an LLMResponse
    containing the generated text, a full execution trace, and (optionally)
    the raw provider response object as an escape hatch.

    Attributes:
        text: The generated output text from the LLM.
        trace: ExecutionTrace with full metadata about how the request was executed.
        raw: Optional escape hatch to the unmodified provider SDK response object
             (e.g., openai.types.chat.ChatCompletion). Allows advanced users to access
             provider-specific fields not exposed by llmcontrol. Usually None unless needed.

    Example:
        >>> response = generate(intent="summarize", input="article", model="gpt-5.2")
        >>> print(response.text)                       # The summary
        >>> print(f"${response.trace.estimated_cost_usd:.5f}")  # Cost
        >>> if response.raw:
        ...     print(response.raw.choices[0].finish_reason)  # Provider-specific field
    """
    text: str
    trace: ExecutionTrace
    raw: Any = None
