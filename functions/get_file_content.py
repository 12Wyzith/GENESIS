import os
from functions.config import MAX_FILE_CHARACTERS
from google.genai import types

def get_file_content(working_directory, file_path):

    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Ensure file_path is within working_directory
        if os.path.commonpath([abs_working_dir, target_path]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check that it’s a regular file
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Attempt to read the file
        with open(target_path, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()

        # Truncate if it exceeds configured limit
        if len(content) > MAX_FILE_CHARACTERS:
            truncated_msg = f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARACTERS} characters]'
            return content[:MAX_FILE_CHARACTERS] + truncated_msg

        return content

    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a specified file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)