import os
from dotenv import load_dotenv
import argparse

from google import genai
from google.genai import types


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("mising gemini api key")
client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="fast gemini LLM access script")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="enable verbose output")
cli_args = parser.parse_args()

def main(args):
    if args.verbose: print(f"User prompt: {args.user_prompt}")
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages
    )

    if args.verbose: print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    if args.verbose: print(f"Response tokens: {response.usage_metadata.prompt_token_count}")
    print(response.text)


if __name__ == "__main__":
    main(cli_args)
