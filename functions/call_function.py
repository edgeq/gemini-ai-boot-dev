from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file
from config import WORKING_DIR

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

def call_function(function_call_part, verbose=False):
    fc_name = function_call_part.name
    fc_args = function_call_part.args

    if verbose:
        print(f"Calling function: {fc_name}({fc_args})")
    else:
        print(f" - Calling function: {fc_name}")

    FUNCTION_MAP = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    if fc_name not in FUNCTION_MAP:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=fc_name,
                    response={"error": f"Unknown function: {fc_name}"},
                )
            ],
        )
    args = dict(fc_args)
    args["working_directory"] = WORKING_DIR

    fc_result = FUNCTION_MAP[fc_name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=fc_name,
                response={"result": fc_result}
            )
        ]
    )