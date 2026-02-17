from src.logger import logging
from src.exception import MyException
# import sys
# logging.info('this is a check message')
# logging.debug('this is a debug message')


# def add(a,b):
#     try:
#         print(a/b)
#     except Exception as e:
#         raise MyException(e,sys)
    
# add(1,0)


from src.pipeline.training_pipeline import TrainingPipeline

pipeline=TrainingPipeline()
pipeline.run_pipeline()