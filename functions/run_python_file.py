import os
import subprocess

from functions.check_path_validity import build_path, Path_Error_Case
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        (validity, target_file) = build_path(working_directory, file_path)
        if validity == Path_Error_Case.NOT_IN_WORKING_DIR:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if validity == Path_Error_Case.SOME_EXCEPTION:
            return f"Error: Some exception!!!"
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file[len(target_file)-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        process = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_directory)
        result = ""
        if process.check_returncode() != 0:
            result +=  "Process exited with code X\n"
        if process.stdout == "" and process.stderr == "":
            result += "No output produced\n"
        else:
            result += f"STDOUT: {process.stdout}\n"
            result += f"STDERR: {process.stderr}\n"
        return result

    except Exception as e:
        return f"Error: {e}"
    
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python script",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path of the script that should be executed",
                },
                "args": {
                    "type": "array",
                    "description": "Contains a list of arguments for the python script"
                }
            },
            "required": ["file_path"]
        },
    },
}