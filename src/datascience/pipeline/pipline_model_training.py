
from src.datascience.components.model_trainer import ModelTrainer
from src.datascience.components.data_transformation import DataTransformation
from src.datascience.config.configuration import ConfigurationManager
from src.datascience import logger

STAGE_NAME="Model Training Stage"


class ModelTraningPipeline:
    def __init__(self):
        pass

    def initate_model_training(self):
        try:
            config=ConfigurationManager()
            model_trainer_config=config.get_model_traning_config()
            model_trainer=ModelTrainer(config=model_trainer_config)
            model_trainer.train()
        except Exception as e:
            raise e
        

if __name__=="__main__":
    try:
        logger.info(f">>>>>>Stage {STAGE_NAME} started <<<<<<")
        obj=ModelTraningPipeline()
        obj.initate_model_training()
        logger.info(f">>>>>>Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
    except Exception as e:
        logger.exception(e)
        raise e


