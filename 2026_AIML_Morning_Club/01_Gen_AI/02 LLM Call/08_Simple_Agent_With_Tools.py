# HW: Write a Python function that severs as a basic calculator with functionalities like +, -, *, /, **, %, // based on user's input

from openai import OpenAI
import os

agent = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

# ---------- Tool-1: Calculator ----------
def calculator(expression: str) -> str:
    """Evaluates & returns the given mathematical expression"""
    try:
        return f"{expression} = {eval(expression)}"
    except Exception as e:
        return str(e)

# ---------- Tool-2: Text Summarizer ----------
def summarizer(text: str) -> str:
    """Summarizes the given text"""
    word_list = text.split()
    summary_list = word_list[ :20]
    summary = " ".join(summary_list)
    return summary

# ---------- Tool-3: Word Counter ----------
def count_words(text: str) -> int:
    """Returns the count of number of words in the given text"""
    word_list = text.split()
    return len(word_list)


# Converting these tools to make them compatible with OpenAI's SDK
tools_list = [
    {
        "type" : "function",
        "function" :{
            "name" : "calculator",
            "description" : "Evaluates & returns the given mathematical expression",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "expression" : {
                        "type" : "string",
                        "description" : "mathematical expression"
                    }
                },
                "required" : ["expression"]
            }
        }
    },
    {
        "type" : "function",
        "function" :{
            "name" : "summarizer",
            "description" : "Summarizes the given text",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "text" : {
                        "type" : "string",
                        "description" : "text to summarize"
                    }
                },
                "required" : ["text"]
            }
        }
    },
    {
        "type" : "function",
        "function" :{
            "name" : "count_words",
            "description" : "Returns the count of number of words in the given text",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "text" : {
                        "type" : "string",
                        "description" : "text to count words of"
                    }
                },
                "required" : ["text"]
            }
        }
    }
]

# ---------------- Conversation Memory ----------------
messages = [
    {
        "role" : "system",

        "content" : """
        You are an intelligent AI assistant.
        Use tools whenever needed.
        Available capabilities:
        - Mathematical calculations
        - Text summary
        - Word counting
        """
    }
]

# ---------------- Welcome Messge ----------------
print()
welcome_msg = ("=" * 20) + (" Multi tool agent started ") + ("=" * 20)
print(welcome_msg.center(150))

# -------------- Chat Loop --------------
print("\n[AI Assistant] : Hi, I am your AI assistant! Ask me for any help or type 'exit' whenever you want to quit.")

while True:
    user_prompt = input("\n[You] : ")
    
    "What are tools in Gen AI? Explain under 100 words."
    
    """
    Gen AI (Generative AI) tools are software/platforms that create human-like content. Examples include LLM APIs (OpenAI GPT, Anthropic Claude), image generators (DALL-E), coding assistants (GitHub Copilot), and data analysis tools. These use large language models and neural networks to help users write, design, code, and learn. They make advanced tasks accessible via simple interfaces.
    """
    
    "I had 500 rupees in my pocket and I spent 150 of them. How much will I have now?"

    if user_prompt.lower() == "exit":
        print("\n[AI Assistant] : I hope I could help you, good bye!")
        break

    # -------------- Updating Context Memory --------------
    messages.append(
        {
            "role" : "user",

            "content" : user_prompt
        }
    )

    response = agent.chat.completions.create(
        
        model= "openrouter/free",

        messages= messages,

        tools= tools_list,

        tool_choice= "auto"

    )
    print("\nModel Called:", response.model)

    # print(f"Response:\n{response.choices[0].message}")
    response = response.choices[0].message

    if response.tool_calls:
        print("\nThere is a tool call.")
        # print(f"Response:\n{response}")
        # print("Tool Call ID:", response.tool_calls[0].id)
        print("Tool Name:", response.tool_calls[0].function.name)
        print("Tool Arguments:", response.tool_calls[0].function.arguments)
        # print("Datatype of Arguments:", type(response.tool_calls[0].function.arguments))

        # -------------- Updating Context Memory --------------
        messages.append(response)

        tool_call = response.tool_calls[0]
        # print("\nResponse:", response)
        tool_name = tool_call.function.name

        import json
        tool_args = json.loads(tool_call.function.arguments)

        if tool_name == "calculator":
            result = calculator(tool_args["expression"])
        elif tool_name == "summarizer":
            result = summarizer(tool_args["text"])
        elif tool_name == "count_words":
            result = count_words(tool_args["text"])
        else:
            result = "Error: Invalid tool name"

        print("\nTool Output:", result)

        # -------------- Updating Context Memory --------------
        messages.append(
            {
                "role" : "tool",

                "tool_call_id" : tool_call.id,

                "content" : str(result)
            }
        )

        # -------------- Final LLM Call --------------
        final_response = agent.chat.completions.create(
            
            model= "openrouter/free",

            messages= messages

        )

        ai_reply = final_response.choices[0].message.content

    else:
        print("\nTool call is not needed, so now I have used my internel knowledge")
        ai_reply = response.content

    # -------------- Updating Context Memory --------------
    messages.append(
        {
            "role" : "assistant",

            "content" : ai_reply
        }
    )

    print("\n[AI Assistant] :", ai_reply)
        