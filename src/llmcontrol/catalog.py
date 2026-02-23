"""Model catalog loader and lookup."""

import yaml
from pathlib import Path
from typing import Any, TypeAlias, cast

from llmcontrol.exceptions import CatalogError

# Type alias for model metadata
ModelMetadata: TypeAlias = dict[str, Any]


class ModelCatalog:
    """
    Loads and manages the model catalog.

    The catalog is a YAML file containing metadata for all supported LLM models.
    This class provides lookup by model_id and validates catalog structure.

    The catalog file is located at: `src/llmcontrol/config/model_catalog.yaml`

    Attributes:
        models: Dictionary mapping model_id → model metadata dict

    Raises:
        CatalogError: If catalog file cannot be loaded or contains invalid data

    Example:
        catalog = ModelCatalog()
        gpt4_data = catalog.get_model("gpt-4o")
        print(f"Cost tier: {gpt4_data['cost_tier']}")
    """

    models: dict[str, Any]

    def __init__(self) -> None:
        """
        Initialize the model catalog by loading from YAML file.

        Raises:
            CatalogError: If the catalog file doesn't exist or is invalid YAML
        """
        catalog_path = Path(__file__).parent / "config" / "model_catalog.yaml"

        if not catalog_path.exists():
            raise CatalogError(f"Model catalog not found at {catalog_path}")

        try:
            with open(catalog_path, 'r') as f:
                data = yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise CatalogError(f"Failed to parse model catalog YAML: {e}")
        except Exception as e:
            raise CatalogError(f"Failed to load model catalog: {e}")

        if not isinstance(data, dict):
            raise CatalogError("Model catalog must be a YAML dict at top level")

        if "models" not in data:
            raise CatalogError("Model catalog must contain a 'models' key")

        if not isinstance(data["models"], dict):
            raise CatalogError("Models in catalog must be a dict")
        self.models = cast(ModelMetadata, data["models"])

    def get_model(self, model_id: str) -> dict[str, Any]:
        """
        Retrieve metadata for a specific model.

        Args:
            model_id: The model identifier (e.g., "gpt-4o", "gpt-5.2")

        Returns:
            Dictionary containing model metadata with keys: provider, display_name,
            cost_tier, quality_tier, latency_tier, capabilities, pricing, context_window

        Raises:
            CatalogError: If the model_id is not found in the catalog

        Example:
            >>> catalog = ModelCatalog()
            >>> model = catalog.get_model("gpt-5.2")
            >>> print(model["pricing"]["input_per_1k"])  # $0.001
        """
        if model_id not in self.models:
            raise CatalogError(f"Model '{model_id}' not found in catalog. Available models: {', '.join(self.models.keys())}")

        return cast(dict[str, Any], self.models[model_id])
