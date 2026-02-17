import logging
from datetime import datetime
import sys
import os
from src.constants import *
from logging.handlers import RotatingFileHandler
from from_root import from_root


LOG_DIR='logs'
LOG_DIR_PATH=os.path.join(from_root(),LOG_DIR)
os.makedirs(LOG_DIR_PATH,exist_ok=True)
LOG_FILE=f'{datetime.now().strftime('%d_%m_%Y_%H_%M_%S')}.log'
LOG_FILE_PATH=os.path.join(LOG_DIR_PATH,LOG_FILE)

def configure_logger():

    logger=logging.getLogger()
    logger.setLevel(logging.DEBUG)

    formatter=logging.Formatter('[%(asctime)s] %(levelname)s %(message)s')

    filehandler=RotatingFileHandler(LOG_FILE_PATH,maxBytes=5*1025*1024)

    console_handler=logging.StreamHandler()
    filehandler.setLevel(logging.DEBUG)
    console_handler.setLevel(logging.DEBUG)
    filehandler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(filehandler)
    logger.addHandler(console_handler)


configure_logger()


    
