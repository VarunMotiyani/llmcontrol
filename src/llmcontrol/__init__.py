"""llmcontrol - Canonical execution and adaptation layer for OpenAI LLM models."""

__version__ = "0.1.0"

from llmcontrol.exceptions import (
    LLMControlError,
    ProviderError,
    UnknownModelError,
    UnsupportedIntentError,
    InputTooLargeError,
    NoModelAvailableError,
)

# Public API will be populated as we build
__all__ = [
    "LLMControlError",
    "ProviderError",
    "UnknownModelError",
    "UnsupportedIntentError",
    "InputTooLargeError",
    "NoModelAvailableError",
]
