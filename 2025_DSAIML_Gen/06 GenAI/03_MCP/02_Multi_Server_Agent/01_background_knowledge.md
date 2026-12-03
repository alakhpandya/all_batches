# Why do we need multiple mcp servers?

Consider the following examples:
1. A front-end designing AI agent
    - This agent is responsible to design front-end of a given project and then it should also push it on our github and finally create a pull request.
    - Imagine we are using an MCP-server that has tools related to create nice front-end designs hence, our agent has to work with two MCP servers: Front-end Design Server & Github MCP Server (to push & to create pull request)

2. A chatbot for a school
    - This chatbot will answer users' questions
    - For this it needs different tools related to students, courses, attendance, calculations etc.
    - Won't it make more organized structure if we put these tools in different servers like "student_server", "attendance_server" etc rather than dumping all the tools in one server?

## A Problem

Our previous code with one server looked like:
```
from mcp import StdioServerParameters
from mcp import stdio_client
from mcp import ClientSession

async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"]
    )
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
```

The issue now is, earlier our client used `ClientSession` to connect to our one & only server using `server_params`

Now we have three (or more) servers, so should we change `server_params`?

Or should we create multiple `ClientSession`?

If so then how our agent will manage multiple `ClientSession`?

What if tools from different servers are tobe called to answer one prompt? For example, what if the user asks - "How many students are there and what is 25 multiplied by 8?"

How to address all these problems?

**Solution: `ClientSessionGroup`**

## **`ClientSessionGroup`**

Its job is to:
- Connect to multiple servers
- Discover tools from all the servers
- Route tool call to the correct server automatically
- Present one, unified tool catalog to our client/agent