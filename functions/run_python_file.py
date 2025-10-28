import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of optional arguments appended to the main script invocation",
                items=types.Schema(type=types.Type.STRING),
            )
        },
        required=["file_path"],  # ← Specify required fields HERE at the OBJECT level
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(
            args=["python", abs_file_path] + (args if args else []),
            timeout=30,
            capture_output=True,
            text=True,
            cwd=abs_working_dir
        )

        # Handle both None and empty string cases
        stdout = completed_process.stdout or ""
        stderr = completed_process.stderr or ""

        if not stdout.strip() and not stderr.strip():
            return "No output produced."

        return_string = f"STDOUT: {stdout} STDERR: {stderr}"

        if completed_process.returncode != 0:
            return_string += f"Process exited with code {completed_process.returncode}"

        return return_string
    except Exception as e:
        f"Error: executing Python file: {e}"
