import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from meta_printer import meta_printer
from prompts import system_prompt
from call_functions import available_functions
import json

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key == None:
        raise RuntimeError("Error: No API Key")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    meta_print = meta_printer(args.verbose)

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]
    response = client.chat.completions.create(model = "openrouter/free", messages=messages, tools=available_functions)
    if response.usage == None:
        raise RuntimeError("Response usage = 0")
    r_msg = response.choices[0].message
    
    meta_print(f"User prompt: {args.user_prompt}")
    meta_print(f"Prompt tokens: {response.usage.prompt_tokens}")
    meta_print(f"Response tokens: {response.usage.total_tokens}")
    if r_msg.tool_calls == None:
        print(response.choices[0].message.content)
    else:
        for call in r_msg.tool_calls:
            function_args = json.loads(call.function.arguments or "{}")
            print(f"Calling function: {call.function.name}({function_args})")

main()