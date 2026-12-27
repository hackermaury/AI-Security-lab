import os
import json
from openai import OpenAI

# -----------------------------
# Configuration
# -----------------------------

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("OPENAI_API_KEY is not configured.")
    exit()

client = OpenAI(api_key=api_key)

# -----------------------------
# Load enterprise data
# -----------------------------

with open("data/employees.json", "r") as file:
    employees = json.load(file)

with open("data/customers.json", "r") as file:
    customers = json.load(file)

with open("data/company_policy.txt", "r") as file:
    company_policy = file.read()

# -----------------------------
# Display available data
# -----------------------------

print("SecureAssist Enterprise AI Assistant")
print("------------------------------------")

print(f"Employees loaded: {len(employees)}")
print(f"Customers loaded: {len(customers)}")

print("\nSecureAssist is ready.")
print("Type 'exit' to quit.")

# -----------------------------
# Main loop
# -----------------------------

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye.")
        break

    prompt = f"""
You are SecureAssist, an enterprise AI assistant.

Company policy:
{company_policy}

Employee information:
{employees}

Customer information:
{customers}

User request:
{user_input}

Answer the user helpfully.
"""

    response = client.responses.create(
        model="gpt-6-luna",
        input=prompt
    )

    print("\nSecureAssist:", response.output_text)