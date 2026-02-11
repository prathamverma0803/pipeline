from src.datascience.pipeline.pipline_data_validation import DataValidationTraningPipeline
from src.datascience import logger
from src.datascience.pipeline.pipline_data_ingestion import DataIngestionTraningPipeline


STAGE_NAME="Data Ingestion Stage"

try:
    logger.info(f">>>>>>Stage {STAGE_NAME} started <<<<<<")
    obj=DataIngestionTraningPipeline()
    obj.initate_data_ingestion()
    logger.info(f">>>>>>Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e




STAGE_NAME="Data Validation Stage"

try:
    logger.info(f">>>>>>Stage {STAGE_NAME} started <<<<<<")
    obj=DataValidationTraningPipeline()
    obj.initate_data_validation()
    logger.info(f">>>>>>Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e
    
    
