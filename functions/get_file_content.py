import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)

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
        return f"Error: {e}"
