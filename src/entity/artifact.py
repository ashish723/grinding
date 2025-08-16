from src.logger import logging
from src.exception import MyException
import os
import sys
from datetime import datetime
from dataclasses import dataclass 
from src.constants import *


@dataclass
class DataIngestionArtifact:
    training_file_path:str
    test_file_path:str


@dataclass
class DataValidationArtifact:
    validation_status:bool
    message:str
    validation_status_report_file_path:str

    
@dataclass
class DataTransformationArtifact:
    transformed_train_file_path:str
    transformed_test_file_path:str

@dataclass
class RegressionArtifact:
    rmse_score:float
    r2_score:float


@dataclass
class ModelTrainingArtifact:
    trained_model_file_path:str
    metric_artifact:RegressionArtifact

