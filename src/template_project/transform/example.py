from template_project.core.config import logger


def clean_data(data: dict) -> dict:
    """
    Exemplo de função de transformação.
    Simula a limpeza e enriquecimento de dados.
    """
    logger.info(f"Transforming data: {data}")
    data["status"] = "processed"
    data["value"] = data["value"] * 1.1  # Adiciona uma margem
    return data
