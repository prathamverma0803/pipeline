from src.datascience.pipeline.pipline_model_training import ModelTraningPipeline
from src.datascience.pipeline.pipline_data_transformaiton import DataTransformationTraningPipeline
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
    
    


STAGE_NAME="Data Transformation Stage"
    
try:
    logger.info(f">>>>>>Stage {STAGE_NAME} started <<<<<<")
    obj=DataTransformationTraningPipeline()
    obj.initate_data_transformation()
    logger.info(f">>>>>>Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e



STAGE_NAME="Model Training Stage"
try:
    logger.info(f">>>>>>Stage {STAGE_NAME} started <<<<<<")
    obj=ModelTraningPipeline()
    obj.initate_model_training()
    logger.info(f">>>>>>Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    logger.exception(e)
    raise e
