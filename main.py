import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import *
from functions.get_files_info import *
from schemas import *
import json
from call_functions import *
import sys

load_dotenv()
API_KEY = os.environ.get("OPENROUTER_API_KEY")
if API_KEY is None:
    raise RuntimeError('OpenRouter API key not found!')

client = OpenAI(
    base_url='https://openrouter.ai/api/v1',
    api_key=API_KEY
)
parser = argparse.ArgumentParser(description='LLM request')
parser.add_argument('prompt', type=str, help='User prompt to send to model')
parser.add_argument('--verbose', action='store_true', help='Enable verbosity')
args = parser.parse_args()

messages = [
    {'role':'system','content':system_prompt},
    {'role':'user','content':args.prompt}
]

def main():
    try:
        response = client.chat.completions.create(
            model='openrouter/free',
            messages=messages,
            tools=available_functions,
        )
        if args.verbose:
            print(f"User prompt: {args.prompt}")
            print(f'Prompt tokens: {response.usage.prompt_tokens}')
            print(f'Response tokens: {response.usage.completion_tokens}')
        message = response.choices[0].message
        messages.append(message)
        if message.tool_calls:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                if 'verbose' in args:
                    result = call_function(tool_call, verbose=True)
                else:
                    result = call_function(tool_call)
                messages.append(result)
                if not result['content']:
                    raise Exception('Content is empty!')
                print(f"Calling function: {result['content']}({function_args})")
        else:
            return
        print(message.content)
            
    except RuntimeError as e:
        print('API call failed!')

if __name__ == '__main__':
    for _ in range(10):
        main()
        