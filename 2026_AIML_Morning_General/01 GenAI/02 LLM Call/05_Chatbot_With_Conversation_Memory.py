from openai import OpenAI
import os

agent = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

print("[AI Fitness Coach]: Hey, I am your AI Fitness Coach!\nAsk me for any help/guideline about your health...")

# ----------------- Building conversation memory -----------------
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
    }
]

print("Type 'quit' whenever you want to exit...")


# ----------------- Chat Loop -----------------
while True:
    user_prompt = input("[You] : ")

    if user_prompt.lower() == "quit":
        break

    # ----------------- Updating user's prompt into conversation memory -----------------
    messages.append(
        {
            "role" : "user",

            "content" : user_prompt
        }
    )

    response = agent.chat.completions.create(

        # model= "meta/muse-ember-1.1:free",

        model= "nvidia/nemotron-3.5-lightning:free",


        messages= messages
    
    )

    ai_reply = response.choices[0].message.content

    
    # ----------------- Updating LLM's response into conversation memory -----------------
    messages.append(
        {
            "role" : "assistant",

            "content" : ai_reply
        }
    )
    
    print(f"[AI Fitness Coach]:\n{ai_reply}")
    print()



print("Thank you for using our chatbot, hope to see you back soon! Have a great time ahead...")