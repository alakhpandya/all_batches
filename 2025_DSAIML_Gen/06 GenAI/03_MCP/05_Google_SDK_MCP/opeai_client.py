# Flow/Architecture:
"""
              User Prompt
                   │
                   ▼
    MCP Client will request to List Tools
                   │
                   ▼
MCP Server will respond with list of all tools
                   │
           Prompt + Tools list
                   │
                   ▼
             OpenRouter LLM
                   │
                   ▼
               Tool Call
                   │
             Tool Executes
                   │
                   ▼
             Returns Result
                   │
                   ▼
             OpenRouter LLM
                   │
         Generates Final Reply
                   │
                   ▼
                 User
"""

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
    from mcp import StdioServerParameters
    server_params = StdioServerParameters(
            command= "python",
            args= ["server.py"]
        )

    from mcp import stdio_client

    # obj = stdio_client(server_params)
    # print(obj)
    # read_stream, write_stream = obj
    # read_stream, write_stream = stdio_client(server_params)
    
    async with stdio_client(server_params) as (read_stream, write_stream):
        # print("read_strem:", read_stream)
        # print("write_strem:", write_stream)

        from mcp import ClientSession
        # session = ClientSession(read_stream, write_stream)

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            tools_obj = await session.list_tools()

            # print("Available Tools:")
            # print(tools_obj)

            import numpy as np
            # print(np.array(tools_obj.tools), "\n\n")
            # for tool in tools_obj.tools:
                # print(tool)
                # print("Name:", tool.name)
                # print("Description:", tool.description)
                # print("Input Schema:", tool.inputSchema)

            openai_tools = convert_mcp_tools(tools_obj.tools)
            # print("\n", openai_tools)

            # prompt = "Hi, I am Alakh Pandya! Greet me please..."
            # prompt = "I had 100 rupees in my wallet and my father gave me 250 rupees and my uncle gave me 300 rupees. How much will I now have?"
            # prompt = "I had 100 rupees in my wallet and my sister took away 70 rupees. How much I will left with?"
            # print("[You] :", prompt)
            prompt = input("[You] : ")

            messages = [
                {
                    "role" : "system",
                    "content" : "You are an AI assistant that does not use its built-in knowledge when a tool is available to answer the user's query. Hence, strictly use tools whenever a suitable tool is available."
                },
                {
                    "role" : "user",
                    "content" : prompt
                }
            ]
            
            from openai import OpenAI
            from dotenv import load_dotenv
            import os
            
            # ---------------------- Agent Creation ----------------------
            load_dotenv()
            agent = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=os.getenv("OPENROUTER_API_KEY")
            )

            # ----------------- LLM Call -----------------
            response = agent.chat.completions.create(
                
                model= "openrouter/free",

                messages= messages,

                tools= openai_tools,

                tool_choice= "auto"
            
            )

            # print("\nResponse:\n", response.choices[0].message)

            msg = response.choices[0].message
            # print("msg:\n", msg)
            # ------------ Updating Conversation Memory ------------
            messages.append(
                msg
            )

            if msg.content:
                print("[AI]: I am not calling any tool but using my built-in knowledge...")
                ai_reply = msg.content
        
            
            else:
                print("[AI]: I think I will need to call a tool to answer this question...")
                
                tool_call = msg.tool_calls[0]

                # print("msg.tool_calls:\n", tool_call)
                tool_name = tool_call.function.name

                tool_args = tool_call.function.arguments

                print("Tool Name:", tool_name)
                # print("Tool Args:", tool_args)
                # print("Tool Args type:", type(tool_args))

                import json
                tool_args = json.loads(tool_args)

                print("Tool Args:", tool_args)
                # print("Tool Args type:", type(tool_args))

                tool_result = await session.call_tool(
                    name = tool_name,
                    arguments = tool_args
                )

                # ------------ Updating Conversation Memory ------------
                messages.append({
                    "role" : "tool",

                    "tool_call_id" : tool_call.id,

                    "content" : str(tool_result)
                })

                print("Tool Output:\n", tool_result.content[0].text)

                # ------------ Final LLM Call ------------

                final_response = agent.chat.completions.create(
                    model= "openrouter/free",
    
                    messages= messages
                )

                ai_reply = final_response.choices[0].message.content

            # ------------ Updating Conversation Memory ------------

            messages.append({
                "role" : "assistant",

                "content" : ai_reply
            })

            print("[AI] :\n", ai_reply)


import asyncio
if __name__ == "__main__":
    asyncio.run(main())