import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    abs_path = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory,file_path))

    if not target.startswith(abs_path + os.sep):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target):
        return f'Error: File "{file_path}" not found.'

    try:
        result = subprocess.run(
            ["python3",target]+ args,

            text=True,
            timeout= 30
        )
        output = []

        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        return "\n".join(output) if output else "No output produced."


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name= "run_python_file",
    description= "Runs a Python file with optional command-line arguments.",
    parameters= types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path":types.Schema(
                type = types.Type.STRING,
                description="this is the path to the file"
            ),
            "args":types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description= "List of command-line arguments to pass to the Python file"
            )
        }
    )

)
