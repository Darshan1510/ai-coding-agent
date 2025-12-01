import os
from google.genai import types
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, file_path))
        
    if not abs_directory.startswith(abs_working_directory):
        return f"Error: {file_path} is not a directory."
    
    if not os.path.isfile(abs_directory):
        return f"Error: {file_path} is not a file."
    
    content = ""
    try:
        with open(abs_directory, 'r') as file:
            content = file.read(MAX_CHARS)
            if len(content) >= MAX_CHARS:
                content += f"[...File \"{file_path}\" truncate at {MAX_CHARS} characters]"
    except Exception as e:
        return f"Exception reading file: {str(e)}"
    return content


get_file_content_tool = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file within a working directory. Returns up to MAX_CHARS characters and truncates if the file is longer.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to working_directory."
            ),
        },
        required=["file_path"],
    )
)