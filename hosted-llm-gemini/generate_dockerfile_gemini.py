import os

import google.generativeai as genai

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise RuntimeError(
        "GOOGLE_API_KEY is not set. Set it in your environment before running this script."
    )

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-pro")

PROMPT = """
Generate an ideal Dockerfile for {language} with best practices. Return only the Dockerfile, without explanations, between two lines so it is easy to copy.
Include:
- Base image
- Installing dependencies
- Setting working directory
- Adding source code
- Running the application
- A multi-stage Docker build
"""


def generate_dockerfile(language):
    response = model.generate_content(PROMPT.format(language=language))
    return response.text


if __name__ == "__main__":
    language = input("Enter the programming language: ").strip()
    if not language:
        raise ValueError("Programming language cannot be empty.")

    dockerfile = generate_dockerfile(language)
    print("\nGenerated Dockerfile:\n")
    print(dockerfile)
