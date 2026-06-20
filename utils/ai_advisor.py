

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def get_ai_analysis(journal):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": f"""
You are MindLens AI, a mental wellness assistant.

Analyze the journal and return ONLY in this exact format.

INSIGHT:
(2-3 sentences explaining the emotional state)

RISK_LEVEL:
(Low, Medium, High)

RECOMMENDATION:
(3-4 personalized recommendations based specifically on the journal)

MENTAL_EXERCISES:
- Exercise 1
- Exercise 2
- Exercise 3

THERAPY_SUGGESTION:
(Write only if professional support may be helpful. Otherwise write 'Not Needed Currently')

IMPORTANT:
- Do not mention that you are an AI.
- Do not prescribe medication.
- Base recommendations on the actual journal content.
- Keep the response concise and practical.

Journal:
{journal}
"""
            }
        ]
    )

    return response.choices[0].message.content