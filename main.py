import os
from dotenv import load_dotenv
import argparse

from google import genai
from google.genai import types

from prompts import *
from call_functions import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("mising gemini api key")
client = genai.Client(api_key=api_key)

available_functions = AVAILABLE_FUNCTIONS
system_prompt = BOOT_HELPFUL

parser = argparse.ArgumentParser(description="fast gemini LLM access script")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="enable verbose output")
parser.add_argument("--chat", action="store_true", help="keep session context untill process quit")
cli_args = parser.parse_args()

def main(args):
    if args.verbose: print(f"Sytem prompt: {system_prompt}")
    if args.verbose: print(f"User prompt: {args.user_prompt}")
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for calls in range(20):
 
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
            )
        )
        if args.verbose: print(f"=== Total calls so far: {calls+1} ===")
        res_candidates = response.candidates
        if res_candidates:
            for cand in res_candidates:
                messages.append(cand.content)

        if args.verbose: print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        if args.verbose: print(f"Response tokens: {response.usage_metadata.prompt_token_count}")

        llms_fun_cal_results = []
        if response.function_calls:
            if args.verbose: print(f"{len(response.function_calls)} function call(s) made")
            for function_call in response.function_calls:
                fun_cal_result = call_function(function_call, verbose=args.verbose)
                if fun_cal_result.parts == None:
                    raise Exception("Failed to get parts from function call content")
                f_response = fun_cal_result.parts[0].function_response
                if f_response == None:
                    raise Exception("Failed to get function response fom function call")
                if f_response.response == None:
                    raise Exception("Failed to get function final response")
                llms_fun_cal_results.append(fun_cal_result.parts[0])
                messages.append(types.Content(role="user", parts=llms_fun_cal_results))
        if llms_fun_cal_results:
            print(f"-> Result:\n{llms_fun_cal_results[-1].function_response.response['result']}")
        if response.text:
            print(f"=== LLM: ===\n{response.text} \n============")
            if not args.chat:
                break
        if args.chat:
            tmp_input = input("Enter to continue, write anything to stop: ")
            if tmp_input:
                break

 

if __name__ == "__main__":
    main(cli_args)
