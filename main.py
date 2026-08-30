import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

conversation = []

print("JARVIS: Hello! I am ready.")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("JARVIS: Goodbye!")
        break

    conversation.append(user)

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=conversation
    )

    conversation.append(response.text)

    print("JARVIS:", response.text)