from openai import OpenAI
import os

agent = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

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
    }
]

print("[AI Fitness Coach] : Hi, I am your personal fitness coach! Ask me for any help/guidelines related to your health. Type 'exit' whenever you want to quit...\n")


# ----------------- Chat Loop -----------------

while True:
    user_prompt = input("[You] : ")

    if user_prompt.lower() == "exit":
        print("Goodbye, wish to see you back soon!")
        break

    # ------ Updating Conversation Memory ------
    messages.append(
        {
            "role" : "user",

            "content" : user_prompt
        }
    )

    print("\nThinking...\n")

    response = agent.chat.completions.create(

        model= "openrouter/free",

        messages= messages

    )

    ai_reply = response.choices[0].message.content

    # ------ Updating Conversation Memory ------
    messages.append(
        {
            "role" : "assistant",

            "content" : ai_reply
        }
    )

    print(f"[AI Fitness Coach] :\n{ai_reply}")
    print(f"\nModel used: {response.model}")