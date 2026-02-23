"""Test that project structure is correctly initialized."""

def test_package_importable():
    """Verify llmcontrol package can be imported."""
    import llmcontrol
    assert hasattr(llmcontrol, '__version__')

def test_version_string():
    """Verify __version__ is set correctly."""
    import llmcontrol
    assert llmcontrol.__version__ == "0.1.0"

def test_exception_classes_importable():
    """Verify all exception classes can be imported."""
    from llmcontrol import (
        LLMControlError,
        ProviderError,
        UnknownModelError,
        UnsupportedIntentError,
        InputTooLargeError,
        NoModelAvailableError,
    )
    assert issubclass(ProviderError, LLMControlError)
    assert issubclass(UnknownModelError, LLMControlError)
    assert issubclass(UnsupportedIntentError, LLMControlError)
    assert issubclass(InputTooLargeError, LLMControlError)
    assert issubclass(NoModelAvailableError, LLMControlError)
