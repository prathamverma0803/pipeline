from src.datascience.components.data_transformation import DataTransformation
from src.datascience.config.configuration import ConfigurationManager
from src.datascience import logger


STAGE_NAME="Data Transformaiton Stage"


class DataTransformationTraningPipeline:
    def __init__(self):
        pass

    def initate_data_transformation(self):
        try:
            config=ConfigurationManager()
            with open(config.config.data_validation.STATUS_FILE,'r') as f:
                status=f.read().split()[-1]
            if status=='False':
                raise Exception("Validation is False")
            data_transformation_config=config.get_data_transformation_config()
            data_transformation=DataTransformation(config=data_transformation_config)
            data_transformation.train_test_splitting()
        except Exception as e:
            raise e
        

if __name__=="__main__":
    try:
        logger.info(f">>>>>>Stage {STAGE_NAME} started <<<<<<")
        obj=DataTransformationTraningPipeline()
        obj.initate_data_transformation()
        logger.info(f">>>>>>Stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
    except Exception as e:
        logger.exception(e)
        raise e
        


