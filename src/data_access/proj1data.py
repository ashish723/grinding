from src.logger import logging
from src.exception import MyException

from src.configuration.mongodb_config import MongodbClient
from src.constants import *
import pandas as pd
import numpy as np



class Projdata:
    def __init__(self):
        try:
            self.mongodbclient=MongodbClient(DB_NAME)
        except Exception as e:
            raise MyException(e,sys)
        

    def export_data_as_df(self,collection_name):
        try:
            collection=self.mongodbclient.database[collection_name]
            logging.info('data loading from mongodb')
            df=pd.DataFrame(list(collection.find()))

            logging.info(f'data fetched from mongodb with len {len(df)}')

            for i in range(16,43):
                df.drop(columns=[f'Unnamed: {i}'],inplace=True)

            if 'id' in df.columns.to_list():
                df.drop(columns=['id'] ,inplace=True)

            df.replace({'na':np.nan},inplace=True)
            return df
        
        except Exception as e:
            raise MyException(e,sys)
        
    def close(self):
        self.mongodbclient.client.close()

        
        



