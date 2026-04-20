from template_project.core.config import logger


def save_to_refined(data: dict) -> None:
    """
    Exemplo de função de carga.
    Simula o salvamento de dados em um Data Warehouse ou Data Lake.
    """
    logger.info(f"Saving refined data: {data}")
    # Aqui entraria a lógica de salvar no Postgres ou S3/MinIO
    logger.success("Data saved to refined layer.")
