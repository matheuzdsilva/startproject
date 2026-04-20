from template_project.core.config import logger


def fetch_raw_data() -> dict:
    """
    Exemplo de função de ingestão.
    Simula a busca de dados de uma API ou Banco de Dados.
    """
    logger.info("Fetching raw data...")
    return {"id": 1, "status": "raw", "value": 100}
