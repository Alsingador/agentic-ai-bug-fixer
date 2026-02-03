import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_path = os.path.abspath(working_directory)
        file_abspath = os.path.join(working_path, file_path)
        file_abspath = os.path.normpath(file_abspath)

        # check file validity
        valid_target_file = os.path.commonpath([working_path, file_abspath]) == working_path
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_abspath):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_abspath.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # run function
        command = ["python", file_abspath]
        if args:
            command.extend(args)
        run_results = subprocess.run(command, capture_output=True, text=True, timeout=30)
        run_stdout = run_results.stdout
        run_stderr = run_results.stderr
        return_code = run_results.returncode

        result_parts = []
        if return_code != 0:
            result_parts.append(f"Process exited with code {return_code}")
        if run_stdout:
            result_parts.append(f"STDOUT: {run_stdout}")
        if run_stderr:
            result_parts.append(f"STDERR: {run_stderr}")
        if not run_stdout and not run_stderr:
            result_parts.append("No output produced")
        return "\n".join(result_parts)
        


    except Exception as e:
        return f"Error: {e}"
