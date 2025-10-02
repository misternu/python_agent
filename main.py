import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    if len(sys.argv) == 1:
        print('Be sure to enter a prompt')
        sys.exit(1)

    messages = [
        types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
    ]

    thinking = True
    loops = 0

    while thinking:
        loops += 1
        if loops > 20:
            print("Too many loops")
            sys.exit(1)

        response = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            )
        )

        for candidate in response.candidates:
            messages.append(candidate.content)

        verbose = '--verbose' in sys.argv
        if verbose:
            print(f'User prompt: {sys.argv[1]}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
        if response.text:
            print(response.text)
        if not response.function_calls:
            sys.exit(0)
        for function_call in response.function_calls:
            try:
                result = call_function(function_call, verbose=verbose)
                if not result.parts[0].function_response.response['result']:
                    raise Exception('No result')
                result_string = result.parts[0].function_response.response['result']
                if verbose:
                    print(f"-> {result_string}")
                messages.append(types.Content(role="user", parts=[types.Part(text=result_string)]))
            except Exception as e:
                print(f'Error in call_function: {e}')
                sys.exit(1)

if __name__ == "__main__":
    main()
