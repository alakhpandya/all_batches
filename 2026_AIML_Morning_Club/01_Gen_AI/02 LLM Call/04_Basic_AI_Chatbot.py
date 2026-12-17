from openai import OpenAI
import os

agent = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

print("[AI Fitness Coach] : Hi, I am your personal fitness coach! Ask me for any help/guidelines related to your health...\n")

user_prompt = input("[You] : ")

# ----------------- Conversation Memory -----------------
messages = [
    {
        "role" : "system",

        "content" : """
        You are a personal fitness coach, your job is to:

        - help clients to improve their overall fitness
        - suggest workouts
        - provide diet advice
        - motivate them

        Never suggest or inspire clients to stop any medications or never guide anything that can be in the contrast to their doctor might have suggested. Also always make a disclaimer that they should not trust the suggestions of AI blindly.
        """
    },
    {
        "role" : "user",

        "content" : user_prompt
    }
]

print("\nThinking...\n")

response = agent.chat.completions.create(

    model= "openrouter/free",

    messages= messages

)

print("[AI Fitness Coach] :\n", response.choices[0].message.content)
print("\nModel used:", response.model)