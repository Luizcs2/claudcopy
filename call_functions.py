from google.genai import types
from functions.get_files_info import *
from functions.run_python_file import *



def call_function(function_call_part,working_directory="./calculator", verbose=False):
    func_name = function_call_part.name

    args = function_call_part.args or {}

    args['working_directory'] = working_directory

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "write_file": write_file,
        "run_python_file": run_python_file,
    }

    if func_name in function_map:
        result = function_map[func_name](**args)
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"result": result},
            )
        ],
)
    else:
        return types.Content(
            role = "tool",
            parts = [
                types.Part.from_function_response(
                    name = func_name,
                    response={"error": f"Unknown function: {func_name}"},
                )
            ]
        )





available_functions = types.Tool(
    function_declarations = [
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)
