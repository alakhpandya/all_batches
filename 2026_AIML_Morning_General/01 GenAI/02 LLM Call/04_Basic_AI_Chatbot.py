from openai import OpenAI
import os

agent = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

# Chatbot for a fitness website
print("[AI Fitness Coach]: Hey, I am your AI Fitness Coach!\nAsk me for any help/guideline about your health...")

user_prompt = input("[You] : ")

messages = [
    {
        "role" : "system",

        "content" : """
        You are a professional fitness coach.

        Your job is to:
        - help clients to improve their overall fitness
        - suggest workout
        - provide diet advice
        - motivate your clients

        Never suggest or inspire to stop any medication or never guide anything that can be in contrast to what client's doctor have suggested.
        """
    },
    {
        "role" : "user",

        "content" : user_prompt
    }
]

response = agent.chat.completions.create(

    model= "nvidia/nemotron-3.5-lightning:free",

    messages= messages

)

# print(response)
ai_reply = response.choices[0].message.content

try:
    reasoning = response.choices[0].message.reasoning
except:
    reasoning = None

print("[AI Fitness Coach] :\n", ai_reply)

if reasoning:
    print("\n[Thoughts] :\n", reasoning)