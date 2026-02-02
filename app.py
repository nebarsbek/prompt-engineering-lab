import os
from openai import OpenAI
from dotenv import load_dotenv

from prompts import ZERO_SHOT_PROMPT, FEW_SHOT_PROMPT, STRUCTURED_PROMPT

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def run_prompt(prompt_template, text):
    """
    Sends a prompt to the LLM and returns the response text
    """
    prompt = prompt_template.format(text=text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()


def main():
    input_text = "The support team was slow and not very helpful."

    print("=== PROMPT ENGINEERING LAB ===\n")

    print("ZERO-SHOT RESULT:")
    print(run_prompt(ZERO_SHOT_PROMPT, input_text))
    print("\n-----------------------------\n")

    print("FEW-SHOT RESULT:")
    print(run_prompt(FEW_SHOT_PROMPT, input_text))
    print("\n-----------------------------\n")

    print("STRUCTURED PROMPT RESULT:")
    print(run_prompt(STRUCTURED_PROMPT, input_text))


if __name__ == "__main__":
    main()
