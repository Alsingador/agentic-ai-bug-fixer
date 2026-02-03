import os
from google.genai import types

SCHEMA_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to file in a given path. Will overide all the contnt of the file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file which will be updated with the content.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that will be written to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        working_path = os.path.abspath(working_directory)
        file_path = os.path.join(working_path, file_path)
        file_path = os.path.normpath(file_path)

        # check file validity
        valid_target_file = os.path.commonpath([working_path, file_path]) == working_path
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, mode='w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
