"""llmcontrol - Canonical execution and adaptation layer for OpenAI LLM models."""

__version__ = "0.1.0"

from llmcontrol.api import generate
from llmcontrol.schema.request import IntentType, LLMRequest
from llmcontrol.schema.response import ExecutionTrace, LLMResponse
from llmcontrol.exceptions import (
    LLMControlError,
    ProviderError,
    UnknownModelError,
    UnsupportedIntentError,
    InputTooLargeError,
    NoModelAvailableError,
)

__all__ = [
    "generate",
    "IntentType",
    "LLMRequest",
    "LLMResponse",
    "ExecutionTrace",
    "LLMControlError",
    "ProviderError",
    "UnknownModelError",
    "UnsupportedIntentError",
    "InputTooLargeError",
    "NoModelAvailableError",
]
