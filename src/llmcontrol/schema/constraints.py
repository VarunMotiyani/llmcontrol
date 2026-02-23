"""Constraint enums for semantic control of LLM responses."""

from enum import Enum


class Tone(str, Enum):
    """
    Tone constraint for generated output.

    Controls the stylistic register of the response.

    Members:
        NEUTRAL: Unbiased and objective tone
        PROFESSIONAL: Formal business tone
        CASUAL: Friendly and conversational tone
    """
    NEUTRAL = "neutral"
    PROFESSIONAL = "professional"
    CASUAL = "casual"


class Audience(str, Enum):
    """
    Target audience for generated output.

    Controls the complexity and depth of explanation.

    Members:
        GENERAL: For general public with no assumed background
        BEGINNER: For those new to the topic
        EXPERT: For subject matter experts
    """
    GENERAL = "general"
    BEGINNER = "beginner"
    EXPERT = "expert"


class Length(str, Enum):
    """
    Requested output length.

    Maps to approximate token counts for the target length.

    Members:
        SHORT: ~256 tokens, fits in one tweet
        MEDIUM: ~1024 tokens, about 4 paragraphs
        LONG: ~4096 tokens, about 16 paragraphs
    """
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"


class Format(str, Enum):
    """
    Output format constraint.

    Controls the structure of the response.

    Members:
        TEXT: Plain text response
        JSON: Structured JSON format
        MARKDOWN: Markdown-formatted text
    """
    TEXT = "text"
    JSON = "json"
    MARKDOWN = "markdown"
