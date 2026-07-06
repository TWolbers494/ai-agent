import os
from .check_path_validity import build_path, Path_Error_Case
class Fileinfo():
    def __init__(self, name, size, is_dir):
        self.name = name
        self.size = size
        self.is_dir = is_dir

def get_files_info(working_directory: str, directory: str = ".") -> str:
    (validity, target_dir) = build_path(working_directory, directory)
    if validity == Path_Error_Case.NOT_IN_WORKING_DIR:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if validity == Path_Error_Case.SOME_EXCEPTION:
        return f"Error: Some exception"
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    file_list = os.listdir(target_dir)
    files_info_list = []
    for file in file_list:
        files_info_list.append(Fileinfo(file, os.path.getsize(os.path.join(target_dir,file)),os.path.isdir(os.path.join(target_dir,file))))
    result = "Result for current directory:\n"
    for file in files_info_list:
        result += f"- {file.name}: file_size={file.size} bytes, is_dir={file.is_dir}\n"

    return result
    
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}