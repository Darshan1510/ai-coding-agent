"""
File Information Tool

Provides functionality to list files and directories with metadata
such as size and type for the AI coding agent.
"""

import os
from google.genai import types


def get_files_info(working_directory: str, directory="."):
    """
    List files and directories in a specified path with metadata.
    
    Args:
        working_directory: The base working directory (absolute path)
        directory: The directory to inspect relative to working_directory (default: ".")
    
    Returns:
        A formatted string containing file information with:
        - File/directory name
        - Size in bytes
        - Whether it's a directory or file
    
    Security:
        Only allows access to paths within the working_directory to prevent
        directory traversal attacks.
    """
    # Get absolute paths to ensure security
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, directory))
    
    # Security check: Ensure the requested directory is within working_directory
    if not abs_directory.startswith(abs_working_directory):
        return f"Error: {directory} is not a directory."

    # List all contents of the directory
    contents = os.listdir(abs_directory)

    # Build the response string with file information
    final_response = ""
    for content in contents:
        content_path = os.path.join(abs_directory, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        final_response += f"-{content} : file_size = {size} bytes, is_dir: {is_dir}\n"
        
    return final_response.strip()


# Function declaration for the Gemini AI tool
get_files_info_tool = types.FunctionDeclaration(
    name="get_files_info",
    description="Returns information about files in a directory, including size and whether each item is a directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory to inspect (relative to working_directory). Defaults to current directory.",
            ),
        }
    )
)
