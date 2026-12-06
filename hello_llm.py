from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

MODEL = "gemini-3.5-flash-lite"

response = client.models.generate_content(
    model=MODEL,
    contents="Suggest a name for a car-dealership assistant.",
    config=types.GenerateContentConfig(
        system_instruction="You are a friendly car-dealership assistant.",
        temperature=0,
        max_output_tokens=300,
    ),
)

print(response.text)
print("Input tokens:", response.usage_metadata.prompt_token_count)
print("Output tokens:", response.usage_metadata.candidates_token_count)