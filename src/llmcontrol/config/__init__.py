"""Configuration and model catalog management."""

import yaml
from pathlib import Path
from typing import Any


def load_model_catalog() -> dict[str, Any]:
    """
    Load the model catalog from YAML file.

    Reads `model_catalog.yaml` from the same directory and parses it.
    The catalog contains metadata for all supported LLM models.

    Returns:
        Parsed catalog dict with structure: {"models": {model_id: manifest, ...}}

    Raises:
        FileNotFoundError: If model_catalog.yaml doesn't exist.
        yaml.YAMLError: If the YAML file is malformed.
    """
    catalog_path = Path(__file__).parent / "model_catalog.yaml"
    with open(catalog_path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
        assert isinstance(data, dict), "Model catalog must be a dict"
        return data


# Load catalog at module import time so it's available to all components
CATALOG = load_model_catalog()
