import asyncio
from mcp import StdioServerParameters
from mcp.client.session_group import ClientSessionGroup

async def main():
    calc_server_params = StdioServerParameters(
        command="python",
        args=["calculator_server.py"]
    )
    stu_server_params = StdioServerParameters(
        command="python",
        args=["student_server.py"]
    )
    attn_server_params = StdioServerParameters(
        command="python",
        args=["attendance_server.py"]
    )
    
    async with ClientSessionGroup() as group:   # same as: group = ClientSessionGroup()
        # Think this as a "connection manager"

        await group.connect_to_server(calc_server_params)
        await group.connect_to_server(stu_server_params)
        await group.connect_to_server(attn_server_params)

        # This is amazing because the SDK handles all this:
        """
        - launching the process
        - opening sessions
        - intialize them
        - tracking them
        """

        print("Available Tools:\n")

        for tool_name in group.tools:
            print(tool_name)

        # ----------- Short, limited porgram -----------
        # Tool Call:
        result = await group.call_tool(
            name= "add",
            arguments= {
                "a" : 150,
                "b" : 200
            }
        )

        print("Calculator Result:\n", result)

        result = await group.call_tool(
            name = "get_student_name",
            arguments={
                "student_id": 105
            }
        )

        print("Student MCP Result:\n", result)

        # ----------- Longer, Closer to real world program -----------
        # User Prompt
        # determin (if-else) if there is a tool call or not
        # Conversation memory build & update
        # Multiple LLM calls

if __name__ == "__main__":
    asyncio.run(main())