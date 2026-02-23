"""Exception classes for llmcontrol."""


class LLMControlError(Exception):
    """
    Base class for all llmcontrol exceptions.

    All operational errors in llmcontrol inherit from this class, allowing
    users to catch all llmcontrol-specific exceptions with a single except clause.
    """


class ProviderError(LLMControlError):
    """
    Raised when a provider SDK call fails.

    Wraps the original SDK exception (e.g., openai.OpenAIError) and adds context
    about which provider and model failed. Always contains the original exception
    in the __cause__ chain for debugging.

    Attributes:
        provider: The provider name (e.g., "openai").
        model: The model ID that failed (e.g., "gpt-5.2").
        original: The original exception from the provider SDK.

    Example:
        try:
            response = generate(intent="summarize", input="test", model="gpt-5.2")
        except ProviderError as e:
            print(f"Provider {e.provider} failed for {e.model}: {e.original}")
    """
    def __init__(self, provider: str, model: str, original: Exception):
        self.provider = provider
        self.model = model
        self.original = original
        super().__init__(f"[{provider}/{model}] {original}")


class CatalogError(LLMControlError):
    """
    Raised when model catalog cannot be loaded or parsed.

    This indicates a problem with the model_catalog.yaml file (missing, malformed YAML,
    or invalid data). Check that the file exists and is valid YAML.
    """


class UnknownModelError(LLMControlError):
    """
    Raised when a model_id is not found in the model catalog.

    This indicates the user requested a model that llmcontrol doesn't know about.
    Check the model_catalog.yaml for available models.
    """


class UnsupportedIntentError(LLMControlError):
    """
    Raised when an intent is not a registered IntentType.

    Valid intents are: "summarize", "explain", "extract", "rewrite", "classify".
    """


class InputTooLargeError(LLMControlError):
    """
    Raised when input text exceeds max_input_chars limit.

    Attributes:
        actual: The actual input length in characters.
        limit: The maximum allowed input length.

    Example:
        try:
            response = generate(intent="summarize", input=huge_text, max_input_chars=32_000)
        except InputTooLargeError as e:
            print(f"Input {e.actual} chars exceeds limit {e.limit}")
    """
    def __init__(self, actual: int, limit: int):
        super().__init__(f"Input length {actual} exceeds limit {limit}.")
        self.actual = actual
        self.limit = limit


class NoModelAvailableError(LLMControlError):
    """
    Raised when model="auto" but no model matches the given preferences.

    This occurs when auto-routing is enabled but no model in the catalog
    satisfies the requested cost/quality/latency preferences.

    Note: v0.1 does not support auto-routing; this is reserved for v0.2.
    """


class CapabilityDroppedWarning(UserWarning):
    """
    Warning issued when a requested capability is not supported by the selected model.

    The request continues without the unsupported capability—this is not an error.
    Users can promote this warning to an exception for strict mode:

        import warnings
        warnings.filterwarnings("error", category=CapabilityDroppedWarning)

    Example message:
        "[llmcontrol] Capability 'reasoning' was requested but 'gpt-4.1' does not support it. Dropped."
    """


class CostEstimateUnavailableWarning(UserWarning):
    """
    Warning issued when pricing data is missing for a model.

    The estimated_cost_usd field in ExecutionTrace will be 0.0 if this warning occurs.
    This typically means the model catalog needs to be updated with current pricing.
    """
