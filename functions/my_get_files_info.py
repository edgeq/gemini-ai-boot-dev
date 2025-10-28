import os

def get_files_info(working_directory, directory="."):
    # accept a directory path,
    # return a string that represents the content of that directory
    try:
        if ".." in directory or directory.startswith("/"):
            raise Exception(f'Cannot list "{directory}" as it is outside the permitted working directory')

        absolute_working_directory_path = os.path.abspath(working_directory);
        full_path = os.path.join(absolute_working_directory_path, directory)
        is_directory = os.path.isdir(full_path)

        if not is_directory:
            raise Exception(f'"{directory}" is not a directory')

        full_path_contents = os.listdir(full_path)
        contents_string_list = list(map(
            lambda item: f"{item}: file_size={os.path.getsize(os.path.join(full_path, item))} bytes is_dir={os.path.isdir(os.path.join(full_path, item))}",
            full_path_contents,
        ))
        contents_string = "\n".join(f"- {item}" for item in contents_string_list)
        # print(contents_string)
        return contents_string
    except Exception as e:
        return f"Error: {e}"
