from openai import OpenAI
import os

agent = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

# Homework
"""
Create a Python function that can serve as a basic calculator which can do addition, subtraction, multiplication, division, power operations as per user's argument.
"""

# -------------- Tool-1: Calculator --------------
def calculator(expression: str) -> str:
    """Evaluates and returns the value of expression given by user"""
    try:
        return f"{expression} = {eval(expression)}"
    except Exception as e:
        return str(e)


# -------------- Tool-2: Text Summarizer --------------
def summarizer(text: str) -> str:
    """Summarizes the given text"""
    word_list = text.split()
    summary_list = word_list[ : 20]
    summary =  " ".join(summary_list)
    return summary

# -------------- Tool-3: Word Counter --------------
def count_words(text: str) -> int:
    """Counts and returns the number of words in the given text"""
    word_list = text.split()
    return len(word_list)

# -------------- Tools Descripiton in OpenAI's Compatible Format --------------
tool_list = [
    {
        "type" : "function",
        "function" : {
            "name" : "calculator",
            "description" : "Evaluates and returns the value of a mathematical expression given by user",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "expression" : {
                        "type" : "string",
                        "description" : "Mathematical Expression"
                    }
                },
                "required" : ["expression"]
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "summarizer",
            "description" : "Summarizes the given text",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "text" : {
                        "type" : "string",
                        "description" : "Text tobe summarized"
                    }
                },
                "required" : ["text"]
            }
        }
    },
    {
        "type" : "function",
        "function" : {
            "name" : "count_words",
            "description" : "Counts and returns the number of words in the given text",
            "parameters" : {
                "type" : "object",
                "properties" : {
                    "text" : {
                        "type" : "string",
                        "description" : "Text to count words of"
                    }
                },
                "required" : ["text"]
            }
        }
    }
]

# -------------- Conversation Memory --------------
messages = [
    {
        "role" : "system",
        "content" : """
        You are an intelligent AI assistant.
        Use tools whenever needed.
        Available capabilities:
        - Mathematical calculation
        - Text summary
        - word counting
        """
    }
]

# -------------- Welcome Message --------------
print()
welcome_msg = ("=" * 20) + (" Multi tool agent started ") + ("=" * 20)
print(welcome_msg.center(150))

# -------------- Chat Loop --------------
print("\n[AI Assistant] : Ask me for any help or type 'exit' whenever you want to quit.")

while True:
    user_prompt = input("\n[You] : ")
    # user_prompt = "I had 500 rupees in my pocket and I spent 150 of them. How much will I have now?"

    """
    In Generative AI, **tools** are external capabilities or plugins that extend a model's abilities beyond its core training. Examples include web search for real-time information, code interpreters for computation and data analysis, image generators, and APIs for integration with external services. Tools let models take actions, retrieve up-to-date knowledge, and interact with the world, enabling more capable and useful AI applications.
    """

    if user_prompt.lower() == "exit":
        print("[AI Assistant] : Hope I helped you, Good bye!")
        break

    # -------------- Updating Conversation Memory --------------
    messages.append(
        {
            "role" : "user",
            "content" : user_prompt
        }
    )

    response = agent.chat.completions.create(
        
        model = "openrouter/free",
        
        messages= messages,

        tools = tool_list,

        tool_choice= "auto"

    )

    print("\nModel Called:", response.model)
    # print("Response:\n", response.choices[0].message)
    response = response.choices[0].message

    if response.tool_calls:
        print("\nThere is a tool call.")
        print("Tool name:", response.tool_calls[0].function.name)
        print("Arguments:", response.tool_calls[0].function.arguments)
        # print("Datatype of arguments:", type(response.tool_calls[0].function.arguments))

        # -------------- Updating context memory --------------
        messages.append(response)

        tool_call = response.tool_calls[0]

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
            result = "Error: Invalid tool"

        print("\nTool output:", result)

        # -------------- Updating context memory --------------
        messages.append(
            {
                "role" : "tool",

                "tool_call_id" : tool_call.id,
                
                "content" : str(result)
            }
        )

        # -------------- Second call to agent --------------
        final_response = agent.chat.completions.create(
            
            model= "openrouter/free",

            messages= messages,

        )

        print("\nModel Called:", final_response.model)
        # print(f"\nFinal Response:\n{final_response}")

        ai_reply = final_response.choices[0].message.content

    else:
        print("There was no tool call.")
        ai_reply = response.content

    # -------------- Updating context memory --------------        
    messages.append(
        {
            "role" : "assistant",
            "content" : ai_reply
        }
    )
    
    print("\n[AI Assistant] :", ai_reply)