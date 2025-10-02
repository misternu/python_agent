import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)

def write_file(working_directory, file_path, content):
    try:
        join_path = os.path.join(working_directory, file_path)
        normalized_file_path = os.path.abspath(join_path)
        normalized_working_directory = os.path.abspath(working_directory)

        common_path = os.path.commonpath([normalized_file_path, normalized_working_directory])
        if common_path != normalized_working_directory:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        dir_path = os.path.dirname(join_path)
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)

        with open(join_path, mode="w") as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return (f"Error: {e}")
