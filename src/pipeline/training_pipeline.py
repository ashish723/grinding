import os
import sys
from src.logger import logging
from src.exception import MyException
from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
from src.components.model_trainer import ModelTrainer
from src.components.data_transformation import DataTransformation

from src.entity.config_entity import DataIngestionConfig,DataValidationConfig,DataTransformationConfig,ModelTrainingConfig
from src.entity.artifact import DataIngestionArtifact,DataValidationArtifact,DataTransformationArtifact,ModelTrainingArtifact


class TrainingPipeline:
    def __init__(self):
        try:
            self.dataingestionconfig=DataIngestionConfig()
            self.datavalidationconfig=DataValidationConfig()
            self.datatransformationconfig=DataTransformationConfig()
            self.modeltrainingconfig=ModelTrainingConfig()
        except Exception as e:
            raise MyException(e,sys)
    
    def start_data_ingestion(self)->DataIngestionArtifact:
        try:
            logging.info('starting data_ingestion')
            logging.info('getting data from mongodb')

            data_ingestion=DataIngestion(self.dataingestionconfig)
            data_ingestion_artifact=data_ingestion.initiate_data_ingestion()

            logging.info("Exited the start_data_ingestion method of TrainPipeline class")
            return data_ingestion_artifact
        except Exception as e:
            raise MyException(e, sys) from e


    def start_data_validation(self,data_ingestion_artifact)->DataValidationArtifact:
        try:
            logging.info('starting data_validation')

            data_ingestion=DataValidation(data_ingestion_artifact=data_ingestion_artifact,data_validation_config=self.datavalidationconfig)

            data_validation_artifact=data_ingestion.initiate_data_validation()
            logging.info("Performed the data validation operation")
            logging.info("Exited the start_data_validataion method of TrainPipeline class")

            return data_validation_artifact
        except Exception as e:
            raise MyException(e, sys) from e
        
    def start_data_transformation(self,data_validation_artifact,data_ingestion_artifact):
        try:
            logging.info('into the data transformation ')
            data_transformation=DataTransformation(data_ingestion_artifact=data_ingestion_artifact,data_validation_artifact=data_validation_artifact
                                                   ,data_transformation_config=self.datatransformationconfig)
            data_transformation_artifact=data_transformation.initiate_data_transformation()
            return data_transformation_artifact
        except Exception as e:
            raise MyException(e,sys)
        

    def start_model_training(self,data_transformation_artifact:DataTransformationArtifact):
        try:
            model_trainer=ModelTrainer(data_transformation_artifact=data_transformation_artifact,model_trainer_config=self.modeltrainingconfig)

            model_trainer_artifact=model_trainer.initiate_model_trainer()
            return model_trainer_artifact
        

        except Exception as e:
            raise MyException(e,sys)
        
        

        

    def run_pipeline(self):
        try:
            data_ingestion_artifact=self.start_data_ingestion()
            data_validation_artifact=self.start_data_validation(data_ingestion_artifact=data_ingestion_artifact)
            data_transformation_artifact=self.start_data_transformation(data_ingestion_artifact=data_ingestion_artifact,
                                                                        data_validation_artifact=data_validation_artifact)
            model_trainer_artifact=self.start_model_training(data_transformation_artifact=data_transformation_artifact)
        except Exception as e:
            raise MyException(e,sys)
