import os
import sys
import yaml
from src.logger import logging
from src.exception import MyException
import numpy as np
import pandas as pd
import pickle
import dill




def read_yaml_file(file_name):
    try:
        with open(file_name,'r') as f:
            return yaml.safe_load(f)
        
    except Exception as e:
        raise MyException(e,sys)
    
def save_numpy_arr(file_path,arr:np.array):
    try:
        dir_path=os.path.dirname(file_path)
        os.makedirs(dir_path,exist_ok=True)
        with open(file_path,'wb') as file_obj:
            np.save(file_obj,arr)
    except Exception as e:
        raise MyException(e,sys)
    

def load_numpy_arr(file_path):
    try:
        with open(file_path,'rb') as file_obj:
            return np.load(file_obj )
    except Exception as e:
        raise MyException(e,sys)
    
def save_object(file_path,obj):
    try:
        logging.info('saving the object')
        os.makedirs(os.path.dirname(file_path),exist_ok=True)

        with open(file_path,'wb') as file_obj:
            dill.dump(obj,file_obj)

        logging.info('exited the save object')
    except Exception as e:
        raise MyException(e,sys)
    
    
    


     


    



