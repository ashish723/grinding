import os
import sys
from src.constants import *
from src.logger import logging
from src.exception import MyException
from src.entity.config_entity import DataIngestionConfig
from src.entity.artifact import DataIngestionArtifact
from src.data_access.proj1data import Projdata
import pandas as pd
from sklearn.model_selection import train_test_split


class DataIngestion:
    def __init__(self,dataingestionconfig=DataIngestionConfig()):
        try:
            self.dataingestionconfig=dataingestionconfig

        except Exception as e:
            raise MyException(e,sys)
        
    def export_data_into_feature_store_train_test(self):
        try:
            feature_store_dir=os.path.dirname(self.dataingestionconfig.feature_store_file_path)
            training_dir_path=os.path.dirname(self.dataingestionconfig.training_file_path)
            os.makedirs(feature_store_dir,exist_ok=True)
            os.makedirs(training_dir_path,exist_ok=True)

            projdata=Projdata()
            df=projdata.export_data_as_df(COLLECTION_NAME)
            projdata.close()
            logging.info('into the export data into feature store')
            df.to_csv(self.dataingestionconfig.feature_store_file_path,index=False,header=True)
            train_set,test_set=train_test_split(df,test_size=TRAIN_TEST_SPLIT_RATIO,random_state=45)
            logging.info('data splitted into train test')

            train_set.to_csv(self.dataingestionconfig.training_file_path,index=False,header=True)
            test_set.to_csv(self.dataingestionconfig.test_file_path,index=False,header=True)

            logging.info('train test set loaded into ar     tifact')
            return df
        
        except Exception as e:
            raise MyException(e,sys)


    def initiate_data_ingestion(self)->DataIngestionArtifact:
        try:
            df=self.export_data_into_feature_store_train_test()

            logging.info('got data from mongo db and saved into train test')

            logging.info("Exited initiate_data_ingestion method of Data_Ingestion class" )

            data_ingestion_artifact=DataIngestionArtifact(training_file_path=self.dataingestionconfig.training_file_path,
                                                          test_file_path=self.dataingestionconfig.test_file_path)

            logging.info(f"Data ingestion artifact: {data_ingestion_artifact}")
            return data_ingestion_artifact
        
        except Exception as e:
            raise MyException(e, sys) from e








            



