import os
from google.genai import types

MAX_CHARS = 10000

SCHEMA_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read content of a file. Will only return the first 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file that will be read.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        working_path = os.path.abspath(working_directory)
        file_path = os.path.join(working_path, file_path)
        file_path = os.path.normpath(file_path)

        # check file validity
        valid_target_file = os.path.commonpath([working_path, file_path]) == working_path
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        # return MAX_CHARS from file
        content = ""
        with open(file_path, mode='r') as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content

    except Exception as e:
        return f"Error: {e}"
