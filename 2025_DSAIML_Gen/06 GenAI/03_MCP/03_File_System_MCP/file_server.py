from mcp.server.fastmcp import FastMCP
from pathlib import Path

mcp = FastMCP(name="File System MCP Server")
WORKSPACE = Path("workspace").resolve()

# print("Actual, absolute path of workspace:", WORKSPACE)

# -------------- Guard Rails To Get A "Safe" Path --------------
def get_safe_path(filename: str) -> Path:

    file_path = (WORKSPACE / filename).resolve()

    # print("file_path =", file_path)
    # print("Parent =", file_path.parent)
    # print("Parents =", file_path.parents)
    # print("\n\nParents:")
    # for item in file_path.parents:
    #     print(item)

    # print("\n")
    # print(file_path.parents == WORKSPACE)
    
    if WORKSPACE not in file_path.parents:
        # print("Access Denied.")
        raise ValueError("Access Denied: Unauthorized Access.")
    # else:
    #     print("Access Granted.")

    return file_path



# get_safe_path("ai_notes.txt")
# get_safe_path("imp_notes.pdf")
# get_safe_path("legal")
# get_safe_path("C:\\Users\\alakh\\Desktop\\all_batches\\2025_DSAIML_Gen\\06 GenAI\\03_MCP\\03_File_System_MCP\\workspace\\ai_notes.txt")
# get_safe_path("C:\\Users\\alakh\\Desktop\\all_batches\\2025_DSAIML_Gen\\06 GenAI\\03_MCP\\03_File_System_MCP\\workspace\\ai_notes.txt")
# get_safe_path("C:\\Users\\alakh\\Desktop\\all_batches\\2025_DSAIML_Gen\\06 GenAI\\02_RAG\\gk-book.pdf")
# get_safe_path("workspace\\ai_notes.txt")
# get_safe_path("workspace\\legal\\privacy_policy.txt")
# This is called Path Traversel Protection

# -------------- Tool-1: Listing all the files --------------
@mcp.tool()
def list_files() -> list[str]:
    """Lists all the files present in the workspace"""

    files = []
    # print("RGlob:", WORKSPACE.rglob("*"))
    # print("RGlob:")
    # for i in WORKSPACE.rglob("*"):
    #     print(i, type(i))
    
    for path in WORKSPACE.rglob("*"):
        if path.is_file():
            relative_path = path.relative_to(WORKSPACE)
            files.append(str(relative_path))

    return files


# print(list_files())

# -------------- Tool-2: Reading a specific files --------------
@mcp.tool()
def read_file(filename: str) -> str:
    """Reads the entire content of the file provided in the argument if it is available in the workspace."""

    file_path = get_safe_path(filename)
    # print("Path:", file_path)
    # print("Type:", type(file_path))

    if not file_path.exists():
        return "File not found."

    if not file_path.is_file():
        return "Path is not a file."

    return file_path.read_text(encoding="utf-8")

# print(read_file("ai_notes.txt"))
# print(read_file("imp_notes.txt"))
# print(read_file("legal"))

# -------------- Tool-3: Search Tool --------------
@mcp.tool()
def search_files(query: str) -> list[dict]:
    """Search for the "query" across all the .txt files present in the workspace"""

    result = []
    for path in WORKSPACE.rglob("*"):
        
        if path.is_file():

            content = path.read_text(encoding="utf-8")

            if query.lower() in content.lower():
                
                result.append({
                    
                    "file" : str(path.relative_to(WORKSPACE)),

                    "matched" : True
                })
            
    return result

# print(search_files("assignment"))
# print(search_files("language"))

# -------------- Tool-4: Get File Info --------------
@mcp.tool()
def get_file_info(filename: str) -> dict:
    """Returns information of a file present in the workspace"""

    file_path = get_safe_path(filename)
    
    if not file_path.exists():
    
        return {
            "error" : "File not found."
        }

    if not file_path.is_file():
        
        return {
            "error" : "Path is not a file."
        }

    return {        
        "name" : file_path.name,

        # "info" : file_path.stat(),
        "size_bytes" : file_path.stat().st_size,

        "extension" : file_path.suffix,

        "relative_path" : str(file_path.relative_to(WORKSPACE))
    }

# print(get_file_info("python_notes.txt"))
# print(get_file_info("legal\\privacy_policy.txt")["size_bytes"])
# from pprint import pprint
# pprint(get_file_info("python_notes.txt"))

# -------------- Resource-1:  --------------
@mcp.resource(
    "workspace://files/{filename}"
)
def get_file_resource(filename: str) -> str:
    """
    Reads a file from the workspace as an MCP resource.
    """
    file_path = get_safe_path(filename)

    if not file_path.exists():
        return "File not found."

    if not file_path.is_file():
        return "Path is not a file."

    return file_path.read_text(encoding="utf-8")

if __name__ == "__main__":
    mcp.run()