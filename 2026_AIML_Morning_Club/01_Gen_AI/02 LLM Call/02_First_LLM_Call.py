from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
agent = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    # api_key="YOUR_API_KEY_GOES_HERE"
    api_key= os.getenv("OPENROUTER_API_KEY")

)

# print("Agent created successfully...")
print("Welcome to Royal AI teacher! Ask something.")
prompt = input("[You] : ")

# Completion chats:
# "What is openrouter?" => Hey chatgpt, COMPLETE this sentence: Openrouter is ...

print("Thinking...")
response = agent.chat.completions.create(

    model= "nvidia/nemotron-3.5-lightning:free",

    messages= [
        {
            "role" : "user",

            # "content" : "Explain what is openrouter under 100 words."
            "content" : prompt
        }
    ]
)

# print(f"Response:\n{response}")
# print(f"Response:\n{response.choices[0]}")
# print(f"Response:\n{response.choices[0].message}")
print(f"[AI] : {response.choices[0].message.content}")