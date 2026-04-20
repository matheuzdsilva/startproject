from template_project.core.config import settings


def test_settings_load():
    assert settings.ENVIRONMENT in ["dev", "prod", "test"]
    assert settings.LOG_LEVEL == "INFO"
