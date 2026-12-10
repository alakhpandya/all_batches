from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
agent = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

print("Welcome to Royal's AI teaching system. Ask something.")

# ---------------- "role" : "system" ----------------

# prompt = input("[You] : ")
prompt = None


# ---------------- Role or Persona Prompting ----------------
messages = [
    {
        "role" : "system",

        # "content" : "You are a IT trainer who teaches to students of Computer Engineering from different colleges in a private computer coaching academy at Ahmedabad"

        "content" : "You are grade-5 teacher in a school at Ahmedabad who teaches AI to young kids"
    },
    {
        "role" : "user",

        "content" : prompt
    }
]

# ---------------- Prompting Techniques : A few shot prompting ----------------

# One shot prompting
messages = [
    {
        "role" : "user",
        "content" : "The party was fun"
    },
    {
        "role" : "assistant",
        "content" : "Positive."
    },
    {
        "role" : "user",
        "content" : "I really admire the efforts you are taking selflessly"
    }
]

# Three shot prompting
messages = [
    {
        "role" : "user",
        "content" : "The party was fun"
    },
    {
        "role" : "assistant",
        "content" : "Positive."
    },
    {
        "role" : "user",
        "content" : "The food was terrible"
    },
    {
        "role" : "assistant",
        "content" : "Negative."
    },
    {
        "role" : "user",
        "content" : "You aproach towards this problem is not that great but it is always good to do something rather than doing nothing."
    },
    {
        "role" : "assistant",
        "content" : "Neutral."
    },
    {
        "role" : "user",
        # "content" : "I really admire the efforts you are taking selflessly"
        # "content" : "You are a poor joke."
        "content" : "Well tried, but these could have been done in a better way."
    }
]

# zero shot prompting
messages = [
    {
        "role" : "system",
        "content" : "You are a sentiment analyst AI, your job is to classify the prompt given by user into positive/negative or neutral sentiment"
    },
    {
        "role" : "user",
        "content" : "The party was fun"
    }
]

response = agent.chat.completions.create(

    model= "openrouter/free",

    messages= messages

)

# print(f"Response :\n{response}")
print("Model Called:", response.model)
print("Provider:", response.model)
print("Tokens Used:", response.usage.total_tokens)

ai_reply = response.choices[0].message.content
print("[AI] :", ai_reply)