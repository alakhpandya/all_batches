# pip install mcp
from mcp.server.fastmcp import FastMCP

# ------------------ Creating Object in FastMCP Class ------------------
mcp_server = FastMCP(name= "Basic MCP Server")


# ------------------ Tools ------------------
@mcp_server.tool()
def greet(name: str) -> str:
    """
    Greets the user.
    """
    return f"Hello {name}, welcome to MCP!!"


@mcp_server.tool()
def add_numbers(a: int, b: int, offset: int=0) -> int:
    """
    Adds two numbers into the offset
    """
    return offset + a + b


if __name__ == "__main__":
    mcp_server.run()


# tools_list = [
#     # tool-1 definition
#     {
#         "type" : "function",
#         "function" : {
#             "name" : "calculator",
#             "description" : "Performs mathematical operations on the given expression",
#             "parameters" : {
#                 "type" : "object",
#                 "properties" : {
#                     "expression" : {
#                         "type" : "string",
#                         "description" : "Mathematical expression"
#                     }
#                 },
#                 "required" : ["expression"]
#             }
#         }
#     },

#     # tool-2 definition
#     {
#         "type" : "function",
#         "function" : {
#             "name" : "summarizer",
#             "description" : "Returns the summary of the given text",
#             "parameters" : {
#                 "type" : "object",
#                 "properties" : {
#                     "text" : {
#                         "type" : "string",
#                         "description" : "Text tobe summarized"
#                     }
#                 },
#                 "required" : ["text"]
#             }
#         }
#     },

#     # tool-3 definition
#     {
#         "type" : "function",
#         "function" : {
#             "name" : "count_words",
#             "description" : "Counts and returns the number of words in the given text",
#             "parameters" : {
#                 "type" : "object",
#                 "properties" : {
#                     "text" : {
#                         "type" : "string",
#                         "description" : "Text to count words of"
#                     }
#                 },
#                 "required" : ["text"]
#             }
#         }
#     }
# ]