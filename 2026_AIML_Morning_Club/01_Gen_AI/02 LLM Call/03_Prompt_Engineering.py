from openai import OpenAI
import os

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
#         "content" : "You are a senior data scientist who works at a leading tech company such as IBM."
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

# ------------------- Generating a structured output -------------------
messages = [
    {
        "role" : "user",

        "content" : """
        Give me the output in jSon format:

        name
        age
        gender

        Student: Mariyam, 19, Female
        """
    }
]

# ------------------- Multi-turn Conversation/Conversation Memory -------------------

# prompt = input("[You] : ")
prompt = None

messages = [
    {
        "role" : "user",

        "content" : "Hi, Devang this side."
    },
    {
        "role" : "assistant",

        "content" : "Hi Devang! What do you want to ask me today?"
    },
    {
        "role" : "user",

        "content" : "I want to write a note on different concepts of Gen AI (each topic under 50 words). So in the subsequent chat, I will provide you names of different topics of GenAI. Here is the first concept: The difference between an AI Agent & an LLM. Use my name somewhere in the note somehow."
    },
    {
        "role" : "assistant",

        "content" : "Devang, think AI agent as a human and LLM as the brain of it."
    },
    {
        "role" : "user",

        "content" : "Tools"
    },
    {
        "role" : "assistant",

        "content" : "Tools gives new ability to the AI agent. Devang think tools as organs of a body like arms, legs etc."
    },
    {
        "role" : "user",

        "content" : prompt
    }
]

# ------------------- Parameter : Temperature -------------------

messages = [
    {
        "role" : "user",

        "content" : "Write approx a 300 word story that starts with - On one evening when I was relaxing on a river bank, all of a sudden I saw a ..."
    }
]
"""
words that may come next are:
Next Words                      Probability
giant fish                      0.08
boat                            0.09
thirsty animal                  0.06
group of crocodiles             0.06
group of fishermen              0.07
man drowning in the water       0.05
group of birds                  0.12
a huge snake                    0.04
children playing                0.10
stream of gold powder           0.008

Threshold of probability : 0.1
words can come = [children playing, group of birds]

Probability threshold : 0.08
words can come = [children playing, group of birds, giant fish, boat]

Probability threshold : 0.05
words can come = [children playing, group of birds, giant fish, boat, thirsty animal, group of crocodiles, group of fishermen, man drowning in the water]

We can notice that as we decrease the threshold, the LLM has more words to choose from and hence even if you ask the same question again, the chances of getting the same words in the answer is less and hence we will notice more "wildness"/"randomness"/"variety"/"creativity" in the response generated by the LLM

The parameter "Temperature" is used to fine-tune this threshold.
"""

# More information about temperature
"""
- The range of the temperature in OpenAI's SDK is in the interval [0.0, 2.0] with 1.0 as default

Guidelines to set temperature
• 0.0 to 0.3 (Low): Makes the output more focused, deterministic, and consistent (best for coding, math, or data extraction).
• 0.7 to 1.0 (Moderate): Balances coherence and creativity (standard for general conversation and writing).
• 1.0 to 2.0 (High): Increases randomness, diversity, and "poetic" or unexpected word choices (best for brainstorming or creative writing such as novel, blog, articles etc).
"""


print("Thinking...")
"""
response = agent.chat.completions.create(

    # model= "openrouter/free",
    # model= "recursive/flint-v1.1:free",
    model= "nvidia/nemotron-3.5-lightning:free",

    # messages= [
    #     {
    #         "role" : "user",
    #         "content" : prompt
    #     }
    # ]
    messages= messages,

    # temperature= 0.0            # minimum possible temperature value - we use this for coding/mathematical prompts

    # temperature= 1.0        # default value for most LLMs

    # temperature= 1.9      # Maximum possible value of temperature in OpenAI family

    temperature= 1.5        # Maximum possible value of temperature for Nemotron family
    # we use high value of temperature when we want more creativity e.g, novel writting, poetry etc
    
    # temperature= 0.7,        # most common - for all the prompts in general, we use 0.5 to 1

)
"""

# ------------------- Parameter : Max Tokens/Max Completion Tokens -------------------

response = agent.chat.completions.create(

    # model= "meta/muse-ember-1.1:free",
    model= "nvidia/nemotron-3.5-lightning:free",


    messages= messages,

    temperature= 1.0,

    max_tokens= 200
    # max_completion_tokens= 100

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