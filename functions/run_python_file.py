import os
from google.genai import types
import subprocess


def run_python_file(working_directory: str, file_path: str, arguments: list = []) -> str:   
    """
    Executes a Python file located at the specified file path within the given working directory.

    Parameters:
    working_directory (str): The base directory where the file is located.
    file_path (str): The relative path to the Python file to be executed.

    Returns:
    str: The output or error message from executing the Python file.
    """

    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
        
    if not abs_file_path.startswith(abs_working_directory):
        return f"Error: {file_path} is not a valid file path."

    if not os.path.isfile(abs_file_path):
        return f"Error: File {file_path} does not exist."

    if not file_path.endswith('.py'):
        return f"Error: {file_path} is not a Python file."

    try:
        final_args = ['python', abs_file_path]
        final_args.extend(arguments)
        output = subprocess.run(final_args, 
                                capture_output=True, 
                                cwd=abs_working_directory, 
                                check=True, 
                                timeout=30)
        final_string = f"""STDOUT:\n{output.stdout.decode()}\nSTDERR:\n{output.stderr.decode()}"""

        if output.stdout == '' and output.stderr == '':
            final_string = "Error: No output from the executed file."
        if output.returncode != 0:
            final_string = f"Error: {file_path} execution failed."
       
        return final_string

    except Exception as e:
        return f"Exception executing file: {file_path}, {str(e)}"
    

run_python_file_tool = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file located at the specified path within the working directory. Returns the STDOUT, STDERR, or error messages.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={

            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the Python file to execute."
            ),
            "arguments": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the Python file.",
                items=types.Schema(type=types.Type.STRING),
                default=[]
            ),
        },
        required=["file_path"],
    )
)