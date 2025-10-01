import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        join_path = os.path.join(working_directory, file_path)
        normalized_file_path = os.path.abspath(join_path)
        normalized_working_directory = os.path.abspath(working_directory)

        if not os.path.isfile(join_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        common_path = os.path.commonpath([normalized_file_path, normalized_working_directory])
        if common_path != normalized_working_directory:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        with open(join_path, mode="r") as file:
            text = file.read(MAX_CHARS)
            if os.path.getsize(normalized_file_path) > MAX_CHARS:
                return text[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            else:
                return text
    except Exception as e:
        print(f"Error: {e}")
