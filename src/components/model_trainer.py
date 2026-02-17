import os
import sys
from src.exception import MyException
from src.logger import logging
from src.entity.config_entity import ModelTrainingConfig
from src.entity.artifact import ModelTrainingArtifact,DataTransformationArtifact,RegressionArtifact
from src.utility import load_numpy_arr,save_object
from sklearn.model_selection import train_test_split
from src.constants import *
from xgboost import XGBRegressor
from sklearn.metrics import root_mean_squared_error
from sklearn.metrics import r2_score



class ModelTrainer:
    def __init__(self,data_transformation_artifact:DataTransformationArtifact,model_trainer_config:ModelTrainingConfig):
        try:
            self.data_transformation_artifact=data_transformation_artifact
            self.model_trainer_config=model_trainer_config
        except Exception as e:
            raise MyException(e,sys)
        
    def get_model_and_artifact(self,train_arr,test_arr):
        try:
            logging.info('into the train test split method')
            x_train, y_train = train_arr[:, :-1], train_arr[:, -1]
            x_test, y_test   = test_arr[:, :-1],  test_arr[:, -1]


            logging.info('model training starting')
            xgb=XGBRegressor(n_jobs=-1,n_estimators=N_ESTIMATORS)
            logging.info('model fitting x_train,y_train')
            xgb.fit(x_train,y_train)
            xgb_ypredict=xgb.predict(x_test)

            xgb_rmse=root_mean_squared_error(y_test,xgb_ypredict)
            xgb_r2=r2_score(y_test,xgb_ypredict)

            print(f'xgb rmse score: {xgb_rmse}  xgboost r2 score {xgb_r2}')
            metricartifact=RegressionArtifact(rmse_score=xgb_rmse,r2_score=xgb_r2)
            logging.info('metric loaded ')

            return xgb,metricartifact
        except Exception as e:
            raise MyException(e,sys)

            
    def initiate_model_trainer(self)->ModelTrainingArtifact:
        try:
            
            logging.info('into the model trainer ')

            train_arr=load_numpy_arr(self.data_transformation_artifact.transformed_train_file_path)
            test_arr=load_numpy_arr(self.data_transformation_artifact.transformed_test_file_path)

            logging.info('loaded train arr and test arr')

            model,modelartifact=self.get_model_and_artifact(train_arr,test_arr)


            save_object(self.model_trainer_config.trained_model_file_path,model)

            model_trainer_artifact=ModelTrainingArtifact(trained_model_file_path=self.model_trainer_config.trained_model_file_path,
                                                         metric_artifact=modelartifact)
            
            return model_trainer_artifact
        
        except Exception as e:
            raise MyException(e,sys)






        

