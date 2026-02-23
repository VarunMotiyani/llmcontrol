"""Test model catalog loading and retrieval."""

from llmcontrol.catalog import ModelCatalog
from llmcontrol.exceptions import CatalogError


def test_catalog_loads_successfully():
    """Test that model catalog YAML file loads without errors."""
    catalog = ModelCatalog()
    assert catalog is not None
    assert len(catalog.models) > 0


def test_catalog_has_all_required_models():
    """Test that catalog includes all required OpenAI models."""
    catalog = ModelCatalog()
    required_models = [
        "gpt-5.2", "gpt-5.2-pro", "gpt-5.2-chat",
        "gpt-5", "gpt-5-mini", "gpt-5-nano",
        "gpt-5.1-codex", "gpt-5.1-codex-mini",
        "gpt-4.1", "gpt-4.1-mini", "gpt-4.1-nano",
        "gpt-4o", "gpt-4o-mini",
        "o3", "o3-pro", "o3-mini",
        "o1", "o1-mini",
    ]
    for model_id in required_models:
        assert model_id in catalog.models, f"Model {model_id} not found in catalog"


def test_catalog_model_has_required_fields():
    """Test that each model in catalog has required fields."""
    catalog = ModelCatalog()
    required_fields = {"provider", "display_name", "cost_tier", "quality_tier", "latency_tier", "capabilities", "pricing", "context_window"}

    for model_id, model_data in catalog.models.items():
        for field in required_fields:
            assert field in model_data, f"Model {model_id} missing required field: {field}"


def test_catalog_pricing_has_input_and_output():
    """Test that pricing data includes input and output rates."""
    catalog = ModelCatalog()
    for model_id, model_data in catalog.models.items():
        pricing = model_data.get("pricing", {})
        assert "input_per_1k" in pricing, f"Model {model_id} missing input_per_1k pricing"
        assert "output_per_1k" in pricing, f"Model {model_id} missing output_per_1k pricing"
        assert pricing["input_per_1k"] > 0, f"Model {model_id} has invalid input pricing"
        assert pricing["output_per_1k"] > 0, f"Model {model_id} has invalid output pricing"


def test_catalog_get_model_returns_dict():
    """Test that get_model() returns model data."""
    catalog = ModelCatalog()
    model_data = catalog.get_model("gpt-4o")
    assert isinstance(model_data, dict)
    assert model_data["provider"] == "openai"


def test_catalog_get_nonexistent_model_raises_error():
    """Test that get_model() raises CatalogError for unknown models."""
    catalog = ModelCatalog()
    try:
        catalog.get_model("nonexistent-model-xyz")
        assert False, "Should have raised CatalogError"
    except CatalogError:
        pass  # Expected


def test_catalog_model_capabilities_are_list():
    """Test that all model capabilities are lists."""
    catalog = ModelCatalog()
    for model_id, model_data in catalog.models.items():
        capabilities = model_data.get("capabilities", [])
        assert isinstance(capabilities, list), f"Model {model_id} capabilities not a list"
