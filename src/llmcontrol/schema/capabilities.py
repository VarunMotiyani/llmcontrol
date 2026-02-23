"""Capability set definition for LLM feature support."""

from dataclasses import dataclass


@dataclass
class CapabilitySet:
    """
    Requested capabilities for an LLM call.

    This dataclass specifies which advanced features are requested.
    Not all models support all capabilities; capability checker will
    validate against model support and issue warnings for unsupported ones.

    Attributes:
        json_output: Whether to request structured JSON response format.
        reasoning: Whether to request extended chain-of-thought reasoning.
        system_prompt: Whether to inject a system-level instruction prompt.
                      Default True since most models support this.

    Example:
        capabilities = CapabilitySet(json_output=True, reasoning=False)
    """
    json_output: bool = False
    reasoning: bool = False
    system_prompt: bool = True
