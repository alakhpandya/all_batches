from openai import OpenAI
import os

agent = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    # api_key= "YOUR_API_KEY_GOES_HERE"
    api_key= os.getenv("OPENROUTER_API_KEY")

)
# print("Agent Created Successfully...")

# completion chats:
# what is API? => COMPLETE this sentence: API is ....
# give me the array of ipl team id,shortName,banner => COMPLETE this sentence: IPL team ID, ShortName and Banner are ...

print("Hi, welcome to Royal's AI teacher. Feel free to ask me any question about AI here.")
prompt = input("[You] : ")


print("Thinking...")
response = agent.chat.completions.create(

    model= "nvidia/nemotron-3.5-lightning:free",

    messages= [
        {
            "role" : "user",

            # "content" : "Explain what are completion type of chats under 100 words."
            "content" : prompt
        }
    ]

)

# print("Response:\n", response)
# print("[AI] :", response.choices[0])
# print("[AI] :", response.choices[0].message)

ai_reply = response.choices[0].message.content
print("[AI] :", ai_reply)