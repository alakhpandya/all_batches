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
# messages = [
#     {
#         "role" : "system",
#         "content" : "You are a sentiment analyst AI who classifies the prompt of the user into Positive, Negative or Neutral category."
#     },
#     {
#         "role" : "user",
#         "content" : "The party was fun"
#     }
# ]

# ------------------- Prompting Techniques : A few shot prompting -------------------

# One-shot prompting
# messages = [
#     {
#         "role" : "user",

#         "content" : "The yesterday's party was fun"
#     },
#     {
#         "role" : "assistant",

#         "content" : "Positive."
#     },
#     {
#         "role" : "user",

#         "content" : "I tried the food in the newly opened restaurant a few days back and it is terrible"
#     }
# ]

# Two-shot prompting
# messages = [
#     {
#         "role" : "user",

#         "content" : "The yesterday's party was fun"
#     },
#     {
#         "role" : "assistant",

#         "content" : "Positive."
#     },
#     {
#         "role" : "user",

#         "content" : "I tried the food in the newly opened restaurant a few days back and it is terrible"
#     },
#     {
#         "role" : "assistant",

#         "content" : "Negative."
#     },
#     {
#         "role" : "user",

#         "content" : "I really admire the efforts you are taking selflessly"
#     }
# ]

# Three-shot prompting
messages = [
    {
        "role" : "user",

        "content" : "The yesterday's party was fun"
    },
    {
        "role" : "assistant",

        "content" : "Positive."
    },
    {
        "role" : "user",

        "content" : "I tried the food in the newly opened restaurant a few days back and it is terrible"
    },
    {
        "role" : "assistant",

        "content" : "Negative."
    },
    {
        "role" : "user",

        "content" : "The course and the faculties are really good but the facilities and the infrastructure can be improved"
    },
    {
        "role" : "assistant",

        "content" : "Neutral."
    },
    {
        "role" : "user",

        # "content" : "I really admire the efforts you are taking selflessly"
        # "content" : "This guy is a poor joke"
        "content" : "Well tried, but this could have been done in a better way."
    }
]

# Zero shot prompting - As we don't give any example, the user prompt itself must be enough explainatory to reduce confusion
messages = [
    {
        "role" : "user",

        "content" : """
        Do the sentiment analysis of the following comment and label it as "Positive"/"Negative" or "Neutral"

        comment: "The course and the faculties are really good but the facilities and the infrastructure can be better"
        """
    }
]


print("Thinking...")
response = agent.chat.completions.create(

    # model= "openrouter/free",
    model= "recursive/flint-v1.1:free",

    messages= messages

)

# ai_reply = response.choices[0].message.content
print("Model selected:", response.model)
print("Tokens used:", response.usage.total_tokens)

try:
    reasoning = response.choices[0].message.reasoning
except Exception as e:
    reasoning = None

# ai_reply = response
ai_reply = response.choices[0].message.content
print(f"[AI] : {ai_reply}")
if reasoning:
    print(f"\nThoughts:\n{reasoning}")