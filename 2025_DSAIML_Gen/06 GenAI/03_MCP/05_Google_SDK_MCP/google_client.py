from google import genai
from google.genai import types
import asyncio
from mcp import (
    StdioServerParameters,
    stdio_client,
    ClientSession
)
import json
import numpy

def convert_mcp_tools(mcp_tools):
    gemini_functions = []

    for tool in mcp_tools:

        gemini_functions.append(
            
            types.FunctionDeclaration(

                name= tool.name,

                description= tool.description,

                parameters= tool.inputSchema

            )

        )

    gemini_tools = [types.Tool(
        function_declarations= gemini_functions
    )]

    return gemini_tools

async def main():
    server_params = StdioServerParameters(
                command= "python",
                args= ["mcp_server.py"]
            )
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools_obj = await session.list_tools()

            # for tool in tools_obj.tools:
            #     print(tool)
            #     print("Name:", tool.name)
            #     print("Description:", tool.description)
            #     print("Input Schema:", tool.inputSchema)
            #     print("\n")

            gemini_tools = convert_mcp_tools(tools_obj.tools)

            # print(f"Gemini Tools:\n{gemini_tools}")
            print("Tools are successfully converted into Gemini format...")

            prompt = input("[You] : ")
            
            # ---------------------- Agent Creation ----------------------

            agent = genai.Client()
            # This will automatically look for system environment variable for your account named: GEMINI_API_KEY
            # If name of your api_key is different then you need to pass argument - "api_key" similarly to OpenAI SDK

            # ----------------- LLM Call -----------------

            # model_id = "gemini-2.5-flash"
            model_id = "gemini-3.5-flash-lite"
            response = agent.models.generate_content(
                
                model= model_id,
                
                contents= prompt,

                config= types.GenerateContentConfig(
                    tools= gemini_tools,
                    temperature= 0.0
                )
            )

            # print(f"Response:\n{response}")
            print("LLM call was made successfully")

            if response.function_calls:
                print("[AI]: I think I will need to call a tool to answer this question...")

                chat = agent.chats.create(
                    model= model_id
                )

                chat.send_message(
                    prompt
                )

                for tool_call in response.function_calls:

                    tool_name = tool_call.name

                    tool_args = tool_call.args

                    print(f"Calling tool: {tool_name} with Arguments: {tool_args}")

                    mcp_result = await session.call_tool(
                        
                        name= tool_name,

                        arguments= tool_args

                    )
                    # print(mcp_result)
                    tool_output = mcp_result.content[0].text
                    print("Tool output:", tool_output)

                    final_response = chat.send_message(
                        types.Part.from_function_response(
                            name= tool_name,
                            response= {
                                "result" : tool_output
                            }
                        )
                    )

                    print("[AI] :", final_response.text)

            else:
                print("[AI]:", response.text)
if __name__ == "__main__":
    asyncio.run(main())