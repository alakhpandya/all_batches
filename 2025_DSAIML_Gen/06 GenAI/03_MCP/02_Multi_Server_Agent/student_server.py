from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="Student Server")

students = {
    101 : "Dharmik",
    102 : "Vidhit",
    103 : "Akshat",
    104 : "Yug",
    105 : "Divyang",
    106 : "Zankhan",
    107 : "Taksh",
    108 : "Om",
    109 : "Kathan",
    110 : "Dhwani",
    111 : "Deep"
}
# print(students[109])
# print(students[115])
# print(students.get(109, "Sorry, this student does not exist."))
# print(students.get(115, "Sorry, this student does not exist."))

@mcp.tool()
def get_student_name(student_id: int) -> str:
    """Gets the name of a student based on their id"""

    return students.get(student_id, "Student not found.")

@mcp.tool()
def total_students() -> int:
    """Returns the total number of students"""

    return len(students)

if __name__ == "__main__":
    mcp.run()

# This server knows nothing about the calculations!