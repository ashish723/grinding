import os
import sys
import numpy as np
import pandas as pd
from src.utility import read_yaml_file,save_numpy_arr
from src.constants import *
from src.logger import logging
from src.exception import MyException
from sklearn.preprocessing import StandardScaler
from src.entity.config_entity import DataTransformationConfig
from src.entity.artifact import DataTransformationArtifact,DataIngestionArtifact,DataValidationArtifact


class DataTransformation:
    def __init__(self,data_ingestion_artifact,data_transformation_config,data_validation_artifact):
        self.dataingestionartifact=data_ingestion_artifact
        self.datatransformationconfig=data_transformation_config
        self.datavalidationartifact=data_validation_artifact
        self._schema_file=read_yaml_file(file_name=SCHEMA_FILE_PATH)

    @staticmethod
    def read_data(file_path):
        try:
            return pd.read_csv(file_path)
        except Exception as e:
            raise MyException(e,sys)
        
    def initiate_data_transformation(self):
        try:

            logging.info('into the data transformation method')

            if self.datavalidationartifact.validation_status==False:
                raise Exception('data validation  is not set')
            train_df=DataTransformation.read_data(file_path=self.dataingestionartifact.training_file_path)
            test_df=DataTransformation.read_data(file_path=self.dataingestionartifact.test_file_path)
            drop_col=[]
           
            for columns in self._schema_file['drop_columns']:
                drop_col.append(columns)
            
            train_df.drop(columns=drop_col,inplace=True)
            test_df.drop(columns=drop_col,inplace=True)
            
            for i in self._schema_file['num_rows_drop']:
                train_df[i]=pd.to_numeric(train_df[i],errors='coerce')
                test_df[i]=pd.to_numeric(test_df[i],errors='coerce')
            
            train_df['Machine']=train_df['Machine'].replace({'Hiecise Machine':'Hiecise','hiecise':'Hiecise'})
            test_df['Machine']=test_df['Machine'].replace({'Hiecise Machine':'Hiecise','hiecise':'Hiecise'})

            train_dummies=pd.get_dummies(train_df['Machine'],dtype=int)
            test_dummies=pd.get_dummies(test_df['Machine'],dtype=int)

            train_df=pd.concat([train_df.drop(columns=['Machine']),train_dummies],axis=1)
            test_df=pd.concat([test_df.drop(columns=['Machine']),test_dummies],axis=1)

            stds=StandardScaler()
            for i in self._schema_file['mm_columns']:
                train_df[i]=stds.fit_transform(train_df[[i]])
                test_df[i]=stds.transform(test_df[[i]])
            target_col = "Finish Dia"
            train_df = train_df[[col for col in train_df.columns if col != target_col] + [target_col]]
            test_df = test_df[[col for col in test_df.columns if col != target_col] + [target_col]]

            os.makedirs(os.path.dirname(self.datatransformationconfig.transformed_train_file_path), exist_ok=True)
            os.makedirs(os.path.dirname(self.datatransformationconfig.transformed_test_file_path), exist_ok=True)

            save_numpy_arr(file_path=self.datatransformationconfig.transformed_train_file_path,arr=np.array(train_df))
            save_numpy_arr(file_path=self.datatransformationconfig.transformed_test_file_path,arr=np.array(test_df))
            logging.info("Data transformation completed successfully")
            dir_name=os.path.dirname(self.datatransformationconfig.transformed_train_file_path)


            return DataTransformationArtifact(transformed_train_file_path=self.datatransformationconfig.transformed_train_file_path,
                                                                  transformed_test_file_path=self.datatransformationconfig.transformed_test_file_path)
            
        except Exception as e:
            raise MyException(e,sys)
                


