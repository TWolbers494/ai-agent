import os
from  functions.check_path_validity import build_path, Path_Error_Case
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        (validity, target_file) = build_path(working_directory, file_path)
        if validity == Path_Error_Case.NOT_IN_WORKING_DIR:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if validity == Path_Error_Case.SOME_EXCEPTION:
            return f"Error: Some exception!!!"
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        truncated = False
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1) != "":
                truncated = True
        if truncated:
            file_content_string +=  f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content_string
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the content of a specified file in the working directory. There is a maximum length that is read. In case the file has more characters than the limit the output is truncated and a statement is added to the end of the output saying that it was truncated",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file that should be read",
                },
            },
            "required": ["file_path"]
        },
    },
}