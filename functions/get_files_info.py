import os

def get_files_info(working_directory, directory="."):
    try:
        join_directory = os.path.join(working_directory, directory)
        normalized_directory_path = os.path.abspath(join_directory)
        normalized_working_directory = os.path.abspath(working_directory)

        if not os.path.isdir(normalized_directory_path):
            return f'Error: "{directory}" is not a directory'
        common_path = os.path.commonpath([normalized_directory_path, normalized_working_directory])
        if common_path != normalized_working_directory:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        result = []
        for name in os.listdir(join_directory):
            join_path = os.path.join(join_directory, name)
            size = os.path.getsize(join_path)
            is_dir = os.path.isdir(join_path)
            result.append(f" - {name}: file_size={size}, is_dir={is_dir}")
        return "\n".join(result)
    except Exception as e:
        return f"Error: {e}"
