import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("OPENAI_API_KEY is not configured.")
    raise SystemExit(1)

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-6-luna",
    input="Explain AI security in one simple sentence."
)

print(response.output_text)