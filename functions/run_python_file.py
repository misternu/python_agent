import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        join_path = os.path.join(working_directory, file_path)
        normalized_file_path = os.path.abspath(join_path)
        normalized_working_directory = os.path.abspath(working_directory)

        common_path = os.path.commonpath([normalized_file_path, normalized_working_directory])
        if common_path != normalized_working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(join_path):
            return f'Error: File "{file_path}" not found.'

        if not join_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        result = subprocess.run(
            ['python3', file_path] + args,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=normalized_working_directory
        )

        output = ""
        if result.stdout:
            output += f'STDOUT: {result.stdout}\n'
        if result.stderr:
            output += f'STDERR: {result.stderr}\n'
        if not result.returncode == 0:
            output += 'Process exited with code {result.returncode}\n'
        if not output:
            return 'No output produced.'
        return output

    except subprocess.TimeoutExpired:
        return "⏰ Process timed out after 30 seconds"

    except Exception as e:
        return f'Error: executing Python file: {e}'
