import os
from google.genai import types

def get_files_info(working_directory, directory="."):
   
    

    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_directory, directory))

        # Ensure target path is within working directory
        if os.path.commonpath([abs_working_dir, target_path]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Ensure target path is a directory
        if not os.path.isdir(target_path):
            return f'Error: "{directory}" is not a directory'

        # List directory contents and format output
        entries = []
        for entry in os.listdir(target_path):
            entry_path = os.path.join(target_path, entry)
            try:
                size = os.path.getsize(entry_path)
                is_dir = os.path.isdir(entry_path)
                entries.append(f"- {entry}: file_size={size} bytes, is_dir={is_dir}")
            except Exception as e:
                entries.append(f"- {entry}: Error: {e}")

        return "\n".join(entries)
    

        

    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description=(
                    "The directory to list files from, relative to the working directory. "
                    "If not provided, lists files in the working directory itself."
                ),
            ),
        },
    ),
)
