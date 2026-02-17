import os
import sys
from datetime import datetime
import pymongo
from src.constants import *
from src.logger import logging
from src.exception import MyException
import certifi
ca=certifi.where()

class MongodbClient:
    client=None
    def __init__(self,database_name):
        try:
            if MongodbClient.client is None:
                if CONNECTION_URL is None:
                    raise Exception('connection url not set')
                MongodbClient.client=pymongo.MongoClient(CONNECTION_URL,tlsCAFile=ca)
            self.client=MongodbClient.client
            self.database=self.client[database_name]
            logging.info('connection set successfully')
            
        except Exception as e:
            raise MyException(e,sys)
        
