import os
from functions.check_path_validity import build_path, Path_Error_Case
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        (validity, target_file) = build_path(working_directory, file_path)
        if validity == Path_Error_Case.NOT_IN_WORKING_DIR:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if validity == Path_Error_Case.SOME_EXCEPTION:
            return f"Error: Some exception!!!"
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    

        
schema_write_file = {
    "type": "function",
    "function": {
        "name": "run_write_file",
        "description": "Writes content to a file. If the file already exists it is overwritten",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file that should be written to.",
                },
                "content": {
                    "type": "string",
                    "description": "Content that should be written"
                }
            },
            "required": ["file_path"]
        },
    },
}