import os
from dotenv import load_dotenv
import argparse

from google import genai
from google.genai import types

from prompts import *
from functions.get_files_info import SCHEMA_get_files_info
from functions.get_file_content import SCHEMA_get_file_content
from functions.run_python_file import SCHEMA_run_python_file
from functions.write_file import SCHEMA_write_file 

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("mising gemini api key")
client = genai.Client(api_key=api_key)

available_functions = types.Tool(
    function_declarations=[SCHEMA_get_files_info]
)
system_prompt = BOOT_HELPFUL

parser = argparse.ArgumentParser(description="fast gemini LLM access script")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="enable verbose output")
cli_args = parser.parse_args()

def main(args):
    if args.verbose: print(f"User prompt: {args.user_prompt}")
    if args.verbose: print(f"Sytem prompt: {system_prompt}")
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
        )
    )

    if args.verbose: print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    if args.verbose: print(f"Response tokens: {response.usage_metadata.prompt_token_count}")
    if response.function_calls:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")

    print(response.text)


if __name__ == "__main__":
    main(cli_args)
