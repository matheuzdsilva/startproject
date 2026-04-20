import pytest
from template_project.core.config import Settings


@pytest.fixture
def test_settings() -> Settings:
    """Retorna uma instância de Settings para uso nos testes."""
    return Settings(ENVIRONMENT="test", LOG_LEVEL="DEBUG")


@pytest.fixture
def sample_raw_data() -> dict:
    """Fixture com dados brutos de exemplo para testes."""
    return {"id": 1, "status": "raw", "value": 100}
