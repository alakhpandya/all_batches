from openai import OpenAI
import os

agent = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)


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

print("[AI Fitness Coach]: Hey, I am your AI Fitness Coach!\nAsk me for any help/guideline about your health, type 'quit' whenever you want to exit...\n")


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

        model= "nvidia/nemotron-3.5-lightning:free",

        messages= messages,

        stream= True

    )

    print(f"\n[AI Fitness Coach]:")

    ai_reply = ""
    for chunks in response:
        # print(chunks)
        # print(chunks.choices[0].delta.content)
        token = chunks.choices[0].delta.content
        if token is not None:
            ai_reply = ai_reply + token
            print(token, end="", flush=True)
    
    print("\n")

    # ----------------- Updating LLM's response into conversation memory -----------------
    messages.append(
        {
            "role" : "assistant",

            "content" : ai_reply
        }
    )