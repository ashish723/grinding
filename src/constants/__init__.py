import os
import sys
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

PIPELINE_NAME=''
ARTIFACT_DIR_NAME='artifact'
# DB_NAME='grindingjsl'
# COLLECTION_NAME='ashishverma'
# CONNECTION_URL="mongodb+srv://ashish42v:nojE5bVMsuNWI17X@ashishverma.o3lpxjf.mongodb.net/?retryWrites=true&w=majority&appName=ashishverma"

DB_NAME=os.getenv('DB_NAME')
COLLECTION_NAME=os.getenv('COLLECTION_NAME')
CONNECTION_URL=os.getenv('CONNECTION_URL')
FILE_NAME='data.csv'
DATA_INGESTION_DIR_NAME='data_ingestion'
DATA_INGESTION_FEATURE_STORE='feature_store'
DATA_INGESTION_INGESTED_DIR='ingested'
TRAINING_FILE_NAME='train.csv'
TESTING_FILE_NAME='test.csv'
PREPROCESSING_OBJ_FILE_NAME='preprocessing.pkl'

TRAIN_TEST_SPLIT_RATIO=0.25


DATA_VALIDATION_DIR_NAME='data_validation'
DATA_VALIDATION_REPORT_FILE_NAME='report.yaml'
SCHEMA_FILE_PATH=os.path.join('config','schema.yaml')


DATA_TRANSORMATION_DIR='data_transformation'
DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR='transformed'
DATA_TRANSFORMATION_TRANSFORMED_OBJ_DIR='transformed_obj'

MODEL_TRAINING_DIR='model_trainer'
MODEL_TRAINER_TRAINED_MODEL_DIR="trained_model"
MODEL_TRAINER_TRAINED_MODEL_NAME='model.pkl'
N_ESTIMATORS=100

