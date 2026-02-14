from google.genai import types

from functions.get_files_info import SCHEMA_get_files_info, get_files_info
from functions.get_file_content import SCHEMA_get_file_content, get_file_content
from functions.run_python_file import SCHEMA_run_python_file, run_python_file
from functions.write_file import SCHEMA_write_file, write_file

WORKING_DIRECTORY = "./ai-workingspace"
AVAILABLE_FUNCTIONS = types.Tool(
    function_declarations=[
        SCHEMA_get_files_info,
        SCHEMA_get_file_content,
        SCHEMA_run_python_file,
        SCHEMA_write_file,
    ]
)

def call_function(function_call, verbose=False):
    if verbose: 
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
        
    function_map = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    function_name = function_call.name or ""
    if not function_name in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        ) 
    else:
        args = dict(function_call.args) if function_call.args else {}
        args["working_directory"] = WORKING_DIRECTORY
        function_result = function_map[function_name](**args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
