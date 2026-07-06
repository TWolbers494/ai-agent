import os
from collections.abc import Callable
from enum import Enum

class Path_Error_Case(Enum): 
    NO_ERROR = 0
    NOT_IN_WORKING_DIR = 1
    SOME_EXCEPTION = 2

def build_path(working_directory: str, directory: str = "."):
    try:
        working_directory_path = os.path.abspath(working_directory)
        directory_path = os.path.join(working_directory_path, directory)
        target_dir  = os.path.normpath(directory_path)
    except Exception as e:
        print("Here")
        return (Path_Error_Case.SOME_EXCEPTION, "")
    return (validate_path(target_dir, working_directory_path), target_dir)
    

def validate_path(target_dir, working_directory_path) -> str:
    
    if not os.path.commonpath([working_directory_path, target_dir]) == working_directory_path:
        return Path_Error_Case.NOT_IN_WORKING_DIR
    return target_dir