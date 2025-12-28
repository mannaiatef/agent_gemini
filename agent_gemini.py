# ----------------------------
# Gemini Agent using google-genai
# ----------------------------

from google import genai
import os
import sys

# ----------------------------
# CONFIG
# ----------------------------
# Read API key from environment variable to avoid committing secrets
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    print("Error: environment variable GOOGLE_API_KEY not set.\nSet it with: export GOOGLE_API_KEY=your_key (or use a .env file).")
    sys.exit(1)

# Create client
client = genai.Client(api_key=API_KEY)

# List available models (optional)
print("--- Available models (partial) ---")
for m in client.models.list():
    print(m.name)
    break  # remove break to show more

# Choose a valid model name (update if needed)
MODEL = "gemini-2.5-flash"  # example working model

# ----------------------------
# TOOLS
# ----------------------------
def multiply(a: int, b: int) -> int:
    return a * b

def who_am_i():
    return "I am a Gemini Agent built without LangChain"

tools = {
    "multiply": multiply,
    "who_am_i": who_am_i
}

# ----------------------------
# AGENT LOOP
# ----------------------------
def agent(prompt: str):
    """
    Send a prompt to Gemini model and return its response.
    """
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )
    return response.text

# ----------------------------
# TEST
# ----------------------------
print("\n--- GEMINI AGENT TEST ---\n")

user_input = "Hello, who are you?"
print("USER:", user_input)
print("AGENT:", agent(user_input))

user_input = "Multiply 6 by 9"
print("\nUSER:", user_input)
print("AGENT:", multiply(6, 9))

user_input = "Explain RAG with a simple example"
print("\nUSER:", user_input)
print("AGENT:", agent(user_input))

print("\n--- END ---\n")
