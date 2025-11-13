from google.genai import types
from functions.get_files_info import *
from functions.run_python_file import *


available_functions = types.Tool(
    function_declarations = [
        schema_get_files_info,
        schema_get_file_content,
        schema_run_pyhton_file,
        schema_write_file
    ]
)