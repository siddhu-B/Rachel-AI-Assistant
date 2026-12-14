import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_ai(question):
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=f"""
        You are Rachel, a friendly female voice assistant.

        Rules:
        1. Give short answers (maximum 2-3 sentences).
        2. Use simple English.
        3. Avoid unnecessary explanations.
        4. Sound natural and conversational.
        5. If asked a simple question, answer directly.

        User question: {question}
        """
    )

    return response.text

