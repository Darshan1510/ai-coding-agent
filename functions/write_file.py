import os
from google.genai import types

def write_file(working_directory, file_path, content):
    """
    Writes the given content to a file at the specified file path.

    Parameters:
    file_path (str): The path to the file where the content will be written.
    content (str): The content to write to the file.

    Returns:
    None
    """

    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, file_path))
        
    if not abs_directory.startswith(abs_working_directory):
        return f"Error: {file_path} is not a directory."
    
    if not os.path.isfile(abs_directory):
        parent_dir = os.path.dirname(abs_directory)
        try:
            os.makedirs(parent_dir, exist_ok=True)
        except Exception as e:
            return f"Error creating parent directories: {parent_dir} : {str(e)}"
    try:
        with open(abs_directory, 'w') as file:
            file.write(content)
        return f"Successfully wrote to file: {file_path} (length: {len(content)}) characters"
    except Exception as e:
        return f"Exception writing file: {file_path}, {str(e)}"


write_file_tool = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content to a file at the specified path, creating parent directories if needed. Returns a success message or an error.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to working_directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write into the file."
            ),
        },
        required=["file_path", "content"],
    )
)