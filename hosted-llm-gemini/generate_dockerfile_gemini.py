import os
from google import genai

# Get API key from the environment (do not paste the key here)
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing. Set your API key first.")

# Configure Gemini
client = genai.Client(api_key=API_KEY)

# Gemini model
MODEL = "gemini-3.5-flash-lite"

# Dockerfile prompt
PROMPT = """
Generate an ideal Dockerfile for {language} with best practices.

Include:
- Base image
- Installing dependencies
- Setting the working directory
- Copying source code
- Running the application
"""

language = input("Enter a programming language: ").strip()

response = client.models.generate_content(
    model=MODEL,
    contents=PROMPT.format(language=language),
)

print(response.text)
