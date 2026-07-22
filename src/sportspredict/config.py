"""Config loading + validation.

Responsibility:
    Load the YAML files in ``config/`` and secrets from ``.env`` into typed,
    validated config objects (Pydantic). Everything downstream receives typed
    config rather than raw dicts, and we fail fast on invalid/missing settings.

Exposes (planned):
    - load_config(sport: str) -> AppConfig
    - AppConfig / SportConfig / ModelConfig models
"""
