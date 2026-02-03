import os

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
