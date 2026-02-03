import os
from google.genai import types

SCHEMA_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        wd_path = os.path.abspath(working_directory)
        dir_path = os.path.join(wd_path, directory)
        dir_path = os.path.normpath(dir_path)

        # check directory validity
        if not os.path.isdir(dir_path):
            return f'Error: "{directory}" is not a directory'

        valid_target_dir = os.path.commonpath([wd_path, dir_path]) == wd_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # check directory content
        dir_content = os.listdir(dir_path)
        content_strings = []
        for item in dir_content:
            item_path = os.path.join(dir_path, item)
            body_parts = []
            body_parts.append(f"file_size={str(os.path.getsize(item_path))} bytes")
            body_parts.append(f"is_dir={str(os.path.isdir(item_path))}")
            content_strings.append(f"- {item}: {', '.join(body_parts)}")
        return "\n".join(content_strings)


    except Exception as e:
        return f"Error: {e}"
