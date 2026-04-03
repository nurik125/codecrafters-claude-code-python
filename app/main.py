import argparse
import os
import sys

from .config import ( READ )
from .utils import ( read_file, txt_to_json )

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

    chat = client.chat.completions.create(
        model="anthropic/claude-haiku-4.5",
        messages=[{"role": "user", "content": args.p}],
        tools=[ READ ]
    )

    if not chat.choices or len(chat.choices) == 0:
        raise RuntimeError("no choices in response")

    print("Logs from your program will appear here!", file=sys.stderr)

    msg = chat.choices[0].message
    tool_calls = msg.tool_calls
    if tool_calls:
        for tool in tool_calls:
            if tool.function.name == "Read":
                arguments_dict = txt_to_json(tool.function.arguments)
                file_content = read_file(arguments_dict['file_path'])
                print(file_content)

    else:     
       print(msg.content)

if __name__ == "__main__":
    main()
