import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("api_key"),
    base_url="https://openrouter.ai/api/v1"
)

user_input = input("You: ")

response = client.chat.completions.create(
    model="inclusionai/ring-2.6-1t:free",
    messages=[
        {
            "role": "user",
            "content": user_input
        }
    ]
)

print("\nAI:")
print(response.choices[0].message.content)