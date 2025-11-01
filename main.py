import sys
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Import all function schemas
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


# -------- SYSTEM PROMPT --------
system_prompt = """
You are a helpful AI coding agent.

Your goal is to reason, inspect, and execute code to fix bugs or fulfill user requests.

You have access to a calculator app located in the `calculator` directory.
- The main entry point is `main.py`.
- Supporting code is in the `pkg` subdirectory.

When a user asks about calculation results or bugs:
1. Run `main.py` with the provided expression.
2. Observe and note the output.
3. Read the relevant source code (e.g., `pkg/calculator.py`) to find the issue.
4. If necessary, fix the bug by writing the corrected file.
5. Re-run the calculator to verify that the fix worked.

You can perform the following operations:
- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths must be relative to the working directory, which is automatically set for safety.
"""



# -------- AVAILABLE FUNCTIONS --------
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)


# -------- FUNCTION CALL HANDLER --------
def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = dict(function_call_part.args)
    function_args["working_directory"] = "./calculator"

    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    # Map of function names to actual implementations
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    # Handle invalid function name
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    try:
        result = function_map[function_name](**function_args)
    except Exception as e:
        result = f"Error executing {function_name}: {str(e)}"

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )


# -------- MAIN CONTENT GENERATION LOOP --------
def generate_content(client, messages, verbose=False):
    for i in range(20):  # limit iterations
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt,
                ),
            )

            # Add model's response candidates to messages
            for candidate in response.candidates:
                messages.append(candidate.content)

            # Handle function calls
            if hasattr(response, "function_calls") and response.function_calls:
                for function_call_part in response.function_calls:
                    function_result = call_function(function_call_part, verbose)
                    messages.append(function_result)

                    # Verbose output of result
                    if (
                        hasattr(function_result, "parts")
                        and function_result.parts
                        and hasattr(function_result.parts[0], "function_response")
                    ):
                        print("->", function_result.parts[0].function_response.response)

            # If text response exists, print and end
            elif hasattr(response, "text") and response.text:
                print("\nFinal response:\n" + response.text)
                break

        except Exception as e:
            print(f"Error during generation: {str(e)}")
            break


# -------- MAIN ENTRY POINT --------
def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = [arg for arg in sys.argv[1:] if not arg.startswith("--")]

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Missing GEMINI_API_KEY in .env file.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
    user_prompt = " ".join(args)
    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    generate_content(client, messages, verbose)


if __name__ == "__main__":
    main()
