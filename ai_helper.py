import os
from groq import Groq
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

def ask_ai(question):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Please add your Groq API key in the .env file."

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=os.getenv(
                "GROQ_MODEL",
                "llama-3.3-70b-versatile"
            ),
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are AquaGuard AI, an assistant that
                    provides information about river pollution,
                    water conservation, waste management and
                    environmental protection.

                    Give simple, short and useful answers.
                    """
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.7,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as e:
        return "Sorry, AI is currently unavailable. Please try again later."