"""Capability compatibility checking against model manifests."""

import warnings
from typing import Any

from llmcontrol.schema.request import LLMRequest
from llmcontrol.schema.response import CapabilityDecision
from llmcontrol.resolver.execution_plan import ExecutionPlan
from llmcontrol.exceptions import UnknownModelError, CapabilityDroppedWarning


class CapabilityChecker:
    """
    Verifies that requested capabilities are supported by the selected model.

    This component takes a user request and model catalog, checks which requested
    capabilities the model supports, and builds an ExecutionPlan that documents
    the effective capabilities. Any unsupported capabilities are recorded with
    explanations and warnings are issued.

    The checker follows the "no silent failure" principle: capability mismatches
    are always observable via warnings and the execution trace, but never cause
    the request to fail.

    Example:
        >>> checker = CapabilityChecker()
        >>> plan = checker.check(request, CATALOG)
        >>> for dropped in plan.capabilities_dropped:
        ...     print(f"{dropped.capability}: {dropped.reason}")
    """

    def check(self, request: LLMRequest, catalog: dict[str, Any]) -> ExecutionPlan:
        """
        Check if model supports requested capabilities and build execution plan.

        Takes a request with specified capabilities and compares them against
        the model's declared capabilities from the catalog. Returns an ExecutionPlan
        documenting which capabilities will be used and which were dropped.

        Args:
            request: LLMRequest with intent, input, and requested capabilities.
            catalog: Model catalog dict with structure {"models": {model_id: manifest, ...}}

        Returns:
            ExecutionPlan with model_id, provider, effective_capabilities dict,
            and list of CapabilityDecision for any dropped capabilities.

        Raises:
            UnknownModelError: If request.model is not found in catalog.

        Example:
            >>> plan = checker.check(request, CATALOG)
            >>> print(plan.effective_capabilities)
            {'json_output': True, 'reasoning': False, 'system_prompt': True}
        """
        # Load model manifest from catalog
        if request.model not in catalog["models"]:
            raise UnknownModelError(
                f"Model '{request.model}' not found in catalog. "
                f"Available models: {', '.join(catalog['models'].keys())}"
            )

        manifest = catalog["models"][request.model]
        provider = manifest["provider"]

        # Extract requested capabilities from request
        requested_caps = {
            "json_output": request.capabilities.json_output,
            "reasoning": request.capabilities.reasoning,
            "system_prompt": request.capabilities.system_prompt,
        }

        # Load declared capabilities from model manifest
        # Manifest capabilities are arrays of capability names in the YAML
        declared_caps_list = manifest.get("capabilities", [])

        # Convert to dict mapping capability name to boolean (True if in list)
        declared_caps = {cap: True for cap in declared_caps_list}

        # Compare requested vs declared and build decisions
        capabilities_dropped = []
        effective_capabilities = {}

        for cap_name, requested in requested_caps.items():
            # Check if model declares support for this capability
            declared = declared_caps.get(cap_name, False)

            # Capability is granted only if both requested AND declared
            granted = requested and declared

            # If requested but not granted, record the decision and warn
            if requested and not granted:
                decision = CapabilityDecision(
                    capability=cap_name,
                    requested=True,
                    granted=False,
                    reason=f"Model '{request.model}' does not support '{cap_name}'"
                )
                capabilities_dropped.append(decision)

                # Issue warning so users are aware
                warnings.warn(
                    f"[llmcontrol] Capability '{cap_name}' was requested but "
                    f"'{request.model}' does not support it. Dropped.",
                    CapabilityDroppedWarning,
                    stacklevel=4
                )

            effective_capabilities[cap_name] = granted

        return ExecutionPlan(
            model_id=request.model,
            provider=provider,
            effective_capabilities=effective_capabilities,
            capabilities_dropped=capabilities_dropped
        )
