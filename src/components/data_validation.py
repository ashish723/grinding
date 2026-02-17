import os
import sys
from src.logger import logging
from src.exception import MyException
from src.entity.config_entity import DataValidationConfig
from src.constants import *
from src.entity.artifact import DataIngestionArtifact,DataValidationArtifact
from src.utility import read_yaml_file
import pandas as pd
import json

class DataValidation:
    def __init__(self,data_ingestion_artifact,data_validation_config):
        try:
            self.data_ingestion_artifact=data_ingestion_artifact
            self.data_validation_config=data_validation_config
            self._schema_file_path=read_yaml_file(file_name=SCHEMA_FILE_PATH)

        except Exception as e:
            raise MyException(e,sys)
        

    def validate_number_of_columns(self,df:pd.DataFrame):
        try:
            status=len(df.columns)==len(self._schema_file_path['columns'])
            logging.info('validation status is  {status}')
            return status
        
        except Exception as e:
            raise MyException(e,sys)
        

    def is_column_exists(self,df:pd.DataFrame):
        try:
            missing_numerical_columns=[]
            missing_catergorical_columns=[]
            for column in self._schema_file_path['numerical_columns']:
                if column not in df.columns:
                    missing_numerical_columns.append(column)
                if len(missing_numerical_columns)>0:        
                    logging.info(f'missing numerical column - s {missing_numerical_columns}')

            for column in self._schema_file_path['categorical_columns']:
                if column not in df.columns:
                    missing_catergorical_columns.append(column)

                if len(missing_catergorical_columns)>0:        
                    logging.info(f'missing numerical column - s {missing_catergorical_columns}')

            if len(missing_catergorical_columns)>0 or len(missing_numerical_columns)>0:
                return False
            else:
                return True

        except Exception as e:
            raise MyException(e,sys)
        
    @staticmethod
    def read_data(file_path):
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise MyException(e,sys)



    def initiate_data_validation(self):
        try:
            train_df,test_df=(DataValidation.read_data(self.data_ingestion_artifact.training_file_path),
                            DataValidation.read_data(self.data_ingestion_artifact.test_file_path)  )
            validation_message=""

            status=self.validate_number_of_columns(train_df)

            if status==False:
                validation_message+='missing columns in the train dataframe'
                logging.info('missing columns in train df')
            else:
                logging.info('size is same')

            validation_message+=validation_message
            status=self.validate_number_of_columns(test_df)

            if status==False:
                validation_message+='missing columns in the test dataframe'
                logging.info('missing columns in test df')
            else:
                logging.info('size is same')
            validation_message+=validation_message

            status=self.is_column_exists(train_df)

            if status==False:
                validation_message+='column name not found'
                logging.info('missing columns in train df')
            else:
                logging.info('column name found well')

            validation_message+=validation_message


            status=self.is_column_exists(test_df)

            if status==False:
                validation_message+='column name not found'
                logging.info('missing columns in test df')
            else:
                logging.info('column name found well')

            validation_message+=validation_message


            validation_stat=len(validation_message)==0

            data_validation_artifact=DataValidationArtifact(
                validation_status=validation_stat,
                message=validation_message,
                validation_status_report_file_path=os.path.join(self.data_validation_config.validation_report_file_path)
            )


            report_dir=os.path.dirname(self.data_validation_config.validation_report_file_path)
            os.makedirs(report_dir,exist_ok=True)

            validation_report={"validation_status":validation_stat,
                               "validation_message":validation_message.strip()}
            
            with open(self.data_validation_config.validation_report_file_path,"w") as report_file:
                json.dump(validation_report,report_file,indent=4)
        
            logging.info("Data validation artifact created and saved to JSON file.")
            logging.info(f"Data validation artifact: {data_validation_artifact}")
            return data_validation_artifact
        except Exception as e:
            raise MyException(e, sys) from e

        

                                