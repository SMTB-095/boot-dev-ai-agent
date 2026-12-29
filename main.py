import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("API_KEY")
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

parser = argparse.ArgumentParser(description="Rahl")
parser.add_argument(
    "user_prompt",
    type=str,
    help="Enter query to send to the vile machines."
)
args = parser.parse_args()


def main():
    messages: list[dict[str, str]] = [
        {
            "role": "user",
            "content": args.user_prompt,
        }
    ]
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )

    if response.usage is None:
        raise RuntimeError("Response usage is None. Check API request status.")

    print(
        f"Prompt tokens: {response.usage.prompt_tokens}\n"
        f"Response tokens: {response.usage.completion_tokens}"
    )
    print("The machine respnds with the following:")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
