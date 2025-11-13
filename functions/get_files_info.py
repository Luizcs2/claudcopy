import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))

    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory,file_path))

    if not target_file.startswith(abs_working_dir + os.sep):
        return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

    if not os.path.isfile(target_file):
        return (f'Error: File not found or is not a regular file: "{file_path}"')

    limit = 10000
    try:
        with open(target_file, "r", encoding= "utf-8") as f:
            file_content = f.read()

        if len(file_content) > limit:
            return file_content[:limit] + f'\n[...File "{file_path}" truncated at {limit} characters]'

        return file_content
    except Exception as e:
        return f'Error: reading file "{file_path}": {e}'

def write_file(working_directory, file_path, content):
    abs_path  = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory,file_path))


    if not target.startswith(abs_path + os.sep):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(target):
        try:
            created = os.makedirs(os.path.dirname(target),exist_ok=True)
        except Exception as e :
            return f'Error: creating or finding "{file_path}" : {e}'

    try:
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: failed to write to "{file_path}" : {e}'




schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
        parameters=types.Schema(
                type=types.Type.OBJECT,
                    properties={
                        "directory": types.Schema(
                            type=types.Type.STRING,
                            description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
                        ),
            },
        ),
)

schema_get_file_content = types.FunctionDeclaration(
    name= "get_file_content",
    description="Returns the content of a file within the working directory",
    parameters=types.Schema(
        type =types.Type.OBJECT,
        properties = {
            "file_path": types.Schema(
                type= types.Type.STRING,
                description = "Path of the file to write to, relative to the working directory."
            )
        }
    )
)

schema_write_file = types.FunctionDeclaration(
    name= "write_file",
    description= "Writes text content to a file within the working directory",
    parameters = types.Schema(
        type= types.Type.OBJECT,
        properties = {
            "file_path":types.Schema(
                type=types.Type.STRING,
                description = "The directory to list files from, relative to the working directory"
            ),
            "content":types.Schema(
                type=types.Type.STRING,
                description= "The text content to write into the file."
            )
        }
    )
)