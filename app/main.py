import argparse
import os
import sys
import json

from .config import *
from .utils import *

from openai import OpenAI

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    messages = [{"role": "user", "content": args.p}]
    running = True
    while running:
        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            tools=[ READ, WRITE, BASH ]
        )

        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")

        # print("Logs from your program will appear here!", file=sys.stderr)

        msg = chat.choices[0].message
        tool_calls = msg.tool_calls

        messages.append({'role': 'assistant', 'content': msg.content, 'tool_calls': msg.tool_calls})

        if tool_calls:
            for tool in tool_calls:
                if tool.function.name == "Read":
                    arguments_dict = json.loads(tool.function.arguments)
                    result = read_file(arguments_dict['file_path'])
                    messages.append({'role': 'tool', 'tool_call_id': tool.id, 'content': result})

                if tool.function.name == "Write":
                    arguments_dict = json.loads(tool.function.arguments)
                    result = write_file(arguments_dict['file_path'], arguments_dict['content'])
                    messages.append({'role': 'tool', 'tool_call_id': tool.id, 'content': result})

                if tool.function.name == "Bash":
                    arguments_dict = json.loads(tool.function.arguments)
                    result = bash(arguments_dict['command'])
                    messages.append({'role': 'tool', 'tool_call_id': tool.id, 'content': result})
            # print(result)
            
        else:
            print(msg.content)
            running=False

if __name__ == "__main__":
    main()
