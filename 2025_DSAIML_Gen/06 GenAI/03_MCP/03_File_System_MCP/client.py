import asyncio
from mcp import ClientSession, StdioServerParameters, stdio_client

async def main():
    server_params = StdioServerParameters(
                command= "python",
                args= ["file_server.py"]
            )
    
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # --------------------- List Tools ---------------------
            tools_obj = await session.list_tools()

            print("---------------- Tools ----------------")
            for tool in tools_obj.tools:
                print(tool)
            print("\n")

            # --------------------- List Resources ---------------------
            resources = await session.list_resources()

            print("---------------- Resources ----------------")
            # for resource in resources:
            #     print(resource)

            # --------------------- List Templates ---------------------
            templates = await session.list_resource_templates()

            # for template in templates:
            #     print(template)


            # --------------------- Tool Call ---------------------
            result = await session.call_tool(
                name= "list_files",
                arguments={}
            )

            # --------------------- Files ---------------------
            # print("Result:")
            # print(result)

            # --------------------- Reading a resource ---------------------
            resource_result = await session.read_resource("workspace://files/ai_notes.txt")

            print("Resources")
            print(resource_result)
            

if __name__ == "__main__":
    asyncio.run(main())