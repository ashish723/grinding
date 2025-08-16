from src.logger import logging
import os
import sys



def get_error_message(error:Exception,error_detail:sys)->str:

    _,_,tb_er=error_detail.exc_info()

    file_name=tb_er.tb_frame.f_code.co_filename
    line_no=tb_er.tb_lineno
    
    error_message=f'error occured at file {file_name} at line {line_no} error message {str(error)}'
    logging.error(error_message)
    return error_message


class MyException(Exception):

    def __init__(self,error_message,error_detail):
        self.error_detail=super().__init__(error_detail)

        self.error_message=get_error_message(error_message,error_detail)

    def __str__(self):
        return self.error_message







