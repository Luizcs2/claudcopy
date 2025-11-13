import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv
from call_functions import *




def main():

    if len(sys.argv) < 2:
        raise Exception ("Must provide a promt")
        return 1

    user_input = sys.argv[1:]
    verbose = False

    if '--verbose' in user_input:
        verbose = True
        user_input.remove('--verbose')


    prompt = " ".join(user_input)

    messages = [types.Content(role= "user", parts=[types.Part(text=prompt)])]

    load_dotenv()
    key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=key)

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    response = client.models.generate_content(
        model = 'gemini-2.0-flash-001',
        contents = messages,
        config= types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt)
    )

    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if not response.function_calls:
        return response.text

    for function_call_part in response.function_calls:
        function_result_content = call_function(function_call_part, verbose=verbose)

        if verbose:
            result_text = function_result_content.parts[0].function_response.response
            print(f"Result of {function_call_part.name}:")
            print(result_text)



if __name__ == "__main__":
    main()
