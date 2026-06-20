
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)



def get_screener_analysis(
    stress,
    sleep,
    motivation,
    anxiety,
    exhaustion
):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": f"""
You are MindLens AI.

Analyze the following behavioral screening answers.

Return ONLY in this format:

INSIGHT:
(2-3 sentence explanation)

RISK_LEVEL:
(Low, Medium, High)

RECOMMENDATION:
(3-4 personalized recommendations)

MENTAL_EXERCISES:
- Exercise 1
- Exercise 2
- Exercise 3

THERAPY_SUGGESTION:
(Needed / Not Needed Currently)

Screening Answers:

Stress: {stress}
Sleep: {sleep}
Motivation: {motivation}
Anxiety: {anxiety}
Exhaustion: {exhaustion}
"""
            }
        ]
    )

    return response.choices[0].message.content