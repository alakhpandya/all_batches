from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
agent = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=os.getenv("OPENROUTER_API_KEY")

)

# -------------------- "role" : "system" --------------------

# prompt = input("[You] : ")
# prompt = None

# messages = [
#     {
#         "role" : "system",

#         "content" : "You are a teacher in grade 5 of an Indian school who teaches AI to the young kids."
#     },
#     {
#         "role" : "user",

#         "content" : prompt
#     }
# ]

# ------------------- Role or Persona Prompting -------------------
messages = [
    {
        "role" : "system",
        "content" : "You are a sentiment analyst AI who classifies the prompt of the user into Positive, Negative or Neutral category."
    },
    {
        "role" : "user",
        "content" : "The party was fun"
    }
]

# ------------------- Prompting Techniques : A few shot prompting -------------------


print("Thinking...")
response = agent.chat.completions.create(

    model= "openrouter/free",

    messages= messages

)

ai_reply = response.choices[0].message.content

print(f"[AI] : {ai_reply}")