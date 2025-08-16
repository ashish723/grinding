from src.logger import logging
from src.exception import MyException
import os
import sys
from datetime import datetime
from dataclasses import dataclass 
from src.constants import *

TIMESTAMP=datetime.now().strftime('%d_%m_%Y_%H_%M_%S')


@dataclass
class TrainingPipelineConfig:
    pipeline=PIPELINE_NAME
    artifact_dir=os.path.join(ARTIFACT_DIR_NAME,TIMESTAMP)
    timestamp:str=TIMESTAMP

trainingpipelineconfig=TrainingPipelineConfig()
@dataclass
class DataIngestionConfig:
    data_ingestion_dir=os.path.join(trainingpipelineconfig.artifact_dir,DATA_INGESTION_DIR_NAME)
    feature_store_file_path=os.path.join(data_ingestion_dir,DATA_INGESTION_FEATURE_STORE,FILE_NAME)
    training_file_path:str=os.path.join(data_ingestion_dir,DATA_INGESTION_INGESTED_DIR,TRAINING_FILE_NAME)
    test_file_path:str=os.path.join(data_ingestion_dir,DATA_INGESTION_INGESTED_DIR,TESTING_FILE_NAME)


@dataclass
class DataValidationConfig:
    data_validation_dir=os.path.join(trainingpipelineconfig.artifact_dir,DATA_VALIDATION_DIR_NAME)
    validation_report_file_path=os.path.join(data_validation_dir,DATA_VALIDATION_REPORT_FILE_NAME)

@dataclass
class DataTransformationConfig:
    data_transformation_dir=os.path.join(trainingpipelineconfig.artifact_dir,DATA_TRANSORMATION_DIR)
    transformed_train_file_path=os.path.join(data_transformation_dir,DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR,TRAINING_FILE_NAME.replace('csv','npy'))
    transformed_test_file_path=os.path.join(data_transformation_dir,DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR,TESTING_FILE_NAME.replace('csv','npy'))


@dataclass
class ModelTrainingConfig:
    model_training_dir_path=os.path.join(trainingpipelineconfig.artifact_dir,MODEL_TRAINER_TRAINED_MODEL_DIR)
    trained_model_file_path=os.path.join(model_training_dir_path,MODEL_TRAINER_TRAINED_MODEL_NAME)




