from template_project.core.config import logger, settings
from template_project.ingest.example import fetch_raw_data
from template_project.load.example import save_to_refined
from template_project.transform.example import clean_data


def main() -> None:
    logger.info(f"Starting pipeline in {settings.ENVIRONMENT} mode...")
    
    # 1. Ingest
    raw_data = fetch_raw_data()
    
    # 2. Transform
    processed_data = clean_data(raw_data)
    
    # 3. Load
    save_to_refined(processed_data)
    
    logger.success("Pipeline completed successfully!")

if __name__ == "__main__":
    main()
