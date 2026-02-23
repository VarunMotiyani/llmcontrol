"""Canonical request schema for LLM operations."""

from dataclasses import dataclass, field
from typing import Literal, TypeAlias

from llmcontrol.schema.constraints import Tone, Audience, Length, Format
from llmcontrol.schema.capabilities import CapabilitySet
from llmcontrol.exceptions import InputTooLargeError


IntentType: TypeAlias = Literal["summarize", "explain", "extract", "rewrite", "classify"]
"""Supported intent types for LLM operations."""


@dataclass
class LLMRequest:
    """
    Canonical request schema for all LLM operations in llmcontrol.

    This is the primary data structure users interact with when calling generate().
    It captures both the content to process and the semantic constraints that
    should guide the LLM's response generation.

    Attributes:
        intent: What the user wants the LLM to do (e.g., "summarize", "explain").
        input: The text to process. Must be non-empty and <= max_input_chars.
        tone: Stylistic register for the response (neutral, professional, casual).
        audience: Target audience level (general, beginner, expert).
        length: Desired output length (short, medium, long).
        output_format: Response structure (text, json, markdown).
        capabilities: Advanced features requested (json_output, reasoning, etc.).
        model: Model identifier or "auto" for automatic selection.
               v0.1 only supports explicit model IDs; "auto" is reserved for v0.2.
        max_input_chars: Maximum input length in characters. Default 32,000.

    Example:
        >>> req = LLMRequest(
        ...     intent="summarize",
        ...     input="Long article text here...",
        ...     tone=Tone.PROFESSIONAL,
        ...     audience=Audience.BEGINNER,
        ...     length=Length.MEDIUM
        ... )
        >>> req.validate()  # Verify before passing to generate()
    """

    # Required fields
    intent: IntentType
    input: str

    # Semantic constraints
    tone: Tone = Tone.NEUTRAL
    audience: Audience = Audience.GENERAL
    length: Length = Length.MEDIUM
    output_format: Format = Format.TEXT

    # Capabilities
    capabilities: CapabilitySet = field(default_factory=CapabilitySet)

    # Model selection
    model: str = "auto"

    # Safety
    max_input_chars: int = 32_000

    def validate(self) -> None:
        """
        Validate request fields for correctness.

        Checks:
        - input is not empty (after stripping whitespace)
        - input length does not exceed max_input_chars

        Raises:
            ValueError: If input is empty or contains only whitespace.
            InputTooLargeError: If input exceeds max_input_chars limit.

        Example:
            >>> req = LLMRequest(intent="summarize", input="Test")
            >>> req.validate()  # Raises nothing if valid
        """
        if len(self.input.strip()) == 0:
            raise ValueError("input cannot be empty.")
        if len(self.input) > self.max_input_chars:
            raise InputTooLargeError(len(self.input), self.max_input_chars)
