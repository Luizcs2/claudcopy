import os

def get_files_info(working_directory, directory = "."):
    try:
        path = os.path.join(working_directory,directory)

        abs_path = os.path.abspath(path)
        abs_working = os.path.abspath(working_directory)

        if not abs_path.startswith(abs_working + os.sep):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(abs_path):
            return f'Error: "{directory}" is not a directory'



        dirlist = os.listdir(abs_path)

        files=[]




        for name in dirlist:
            full_path = os.path.join(abs_path,name)
            isdir = os.path.isdir(abs_path)
            if os.path.isfile(full_path):
                size = os.path.getsize(full_path) if os.path.isfile(full_path) else 0
                files.append((name,size,isdir))

        output = [f"{name}: file_size={size} bytes, is_dir = {isdir}" for name,size,isdir in files]


        return "\n".join(output)
    except Exception as e:
        return f'Error: {e}'



