from dotenv import load_dotenv
from openai import OpenAI
from mcp import (
    stdio_client,
    StdioServerParameters,
    ClientSession
)
import os
import asyncio
import json

def convert_mcp_tools(mcp_tools):
    openai_tools = []

    for tool in mcp_tools:

        openai_tools.append({
            
            "type" : "function",

            "function" : {

                "name" : tool.name,

                "description" : tool.description,

                "parameters" : tool.inputSchema

            }

        })
    
    return openai_tools  

async def main():
    load_dotenv()
    client = OpenAI(
        
        api_key= os.getenv("OPENROUTER_API_KEY"),

        base_url= os.getenv("OPENAI_API_BASE")      # my system env var name

    )

    # MODEL = os.getenv("OPENAI_MODEL_NAME")      # model name in my system account env (higher priority)
    MODEL = os.getenv("MODEL_NAME")     # model name in .env file (second priority)

    # print("Model:", MODEL)

    server_params = StdioServerParameters(
    
        command= "python",
    
        args=["sql_mcp_server.py"]
    
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            all_tools = await session.list_tools()

            openai_tools = convert_mcp_tools(all_tools.tools)

            # Chat loop
            print('Type "exit" whenver you want to quit.')
            print("I am your SQL assistant, please ask anything you want to know from companies data")
            
            while True:

                question = input("[You] : ")
                
                if question.lower() == "exit":
                    break

                messages = [
                    {
                        "role" : "user",

                        "content" : question
                    }
                ]

                while True:
                    response = client.chat.completions.create(

                        model= MODEL,

                        messages= messages,

                        tools= openai_tools,

                        tool_choice= "auto"
                    
                    )

                    assistant = response.choices[0].message
                    # print("[AI] :", assistant)

                    # if assistant.reasoning:
                    #     print(f"\nThinking:\n{assistant.reasoning}")

                    
                    if not assistant.tool_calls:
                        
                        ai_response = assistant.content

                        print("[AI] :", ai_response)

                        messages.append({
                            "role" : "assistant",

                            "content" : ai_response
                        })

                        break


                    messages.append(assistant)

                    for tool_call in assistant.tool_calls:

                        # print("Tool Call object:\n", tool_call)

                        tool_name = tool_call.function.name

                        arguments = json.loads(tool_call.function.arguments)
                        # print("Arguments:", arguments)
                        # print("Type:", type(arguments))

                        print(f"Calling tool - {tool_name}")

                        print(f"Arguments - {arguments}")

                        result = await session.call_tool(

                            name = tool_name,

                            arguments = arguments

                        )

                        # print(f"Tool output:\n{result}")

                        messages.append({
                        
                            "role" : "tool",

                            "tool_call_id" : tool_call.id,
                            
                            "content" : str(result)
                        
                        })
                        # print("[AI] :", result)


if __name__ == "__main__":
    asyncio.run(main())