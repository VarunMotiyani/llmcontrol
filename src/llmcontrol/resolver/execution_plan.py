"""Execution plan resulting from model resolution and capability checking."""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ExecutionPlan:
    """
    Result of model resolution and capability compatibility checking.

    Contains the selected model, provider, and which capabilities will actually
    be available for the request. This plan is used by subsequent stages
    (prompt adaptation, provider invocation) to know exactly what to do.

    Attributes:
        model_id: The model ID that will handle the request (e.g., "gpt-5.2").
        provider: The provider name (e.g., "openai").
        effective_capabilities: Dict mapping capability name → whether it will be used.
                               Example: {"json_output": True, "reasoning": False, "system_prompt": True}
        capabilities_dropped: List of CapabilityDecision objects for capabilities
                            that were requested but not supported. Users can inspect
                            this to understand what was not available.

    Example:
        >>> plan = checker.check(request, CATALOG)
        >>> print(f"Using model {plan.model_id} from {plan.provider}")
        >>> if plan.capabilities_dropped:
        ...     for dropped in plan.capabilities_dropped:
        ...         print(f"Dropped {dropped.capability}: {dropped.reason}")
    """
    model_id: str
    provider: str
    effective_capabilities: dict[str, bool] = field(default_factory=dict)
    capabilities_dropped: list[Any] = field(default_factory=list)
