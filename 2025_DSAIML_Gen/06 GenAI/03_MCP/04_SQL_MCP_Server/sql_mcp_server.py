import sqlite3
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("SQL Server")

connection = sqlite3.connect(
    database="database.db"
)
cursor = connection.cursor()

# ---------------------- Tool-1 ----------------------
@mcp.tool()
def list_tables() -> list:
    """Returns list of all the tables present in the database"""
    # cursor.execute("""
    #     SELECT *
    #     FROM sqlite_master
    # """)
    cursor.execute("""
        SELECT *
        FROM sqlite_master
        WHERE type = "table"
    """)

    # sqlite_master: is a invisible table created by sqlite itself to store and keep the metadata of the database (all the information about the database) handy. 
    # Example:
    """
    type        name            sql
    table       customers       create table customers...
    table       products        create table products...
    table       orders          create table orders...
    index       ...             ...
    view        ...             ...
    view        ...             ...
    trigger     ...             ...
    """
    rows = cursor.fetchall()
    # rows = cursor.fetchone()
    # rows = cursor.fetchmany(2)

    # Fetchall: fetches all the rows returned by a query, converts them in form of a list of tuples and returns that list. Other methods similar to cursor.fetchall() are:
    # fetchone(): fetches the first row
    # fetchmany(7): fetches first 7 rows
    # Example: if the query is "SELECT * FROM customers", the fetchall() will return:
    """
    [
        (1,"Alice","Ahmedabad"),
        (2,"Bob","Surat"),
        (3,"Charlie","Rajkot"),
        (4,"David","Ahmedabad")
    ]
    """
    # return rows
    result = []
    for tup in rows:
        # print(tup)
        if tup[0] == "table":
            result.append(tup[2])
    
    return result

# print(list_tables())

# ---------------------- Tool-2 ----------------------
@mcp.tool()
def describe_table(table_name: str) -> list[dict]:
    """Returns the names & datatypes of the columns of the table provided in the argument"""

    cursor.execute(f"""
        PRAGMA table_info({table_name})
    """)

    # PRAGMA in sqlite3 is same as DESCRIBE in mySql.
    # In mySql, we would write this query as - f"DESCRIBE table {table_name}""

    rows = cursor.fetchall()
    # print(rows)

    columns = []
    for tup in rows:
        columns.append({
            "column_name" : tup[1],

            "datatype" : tup[2]
        })

    # print(columns)
    return columns

# describe_table("orders")

# ---------------------- Tool-3 ----------------------
@mcp.tool()
def execute_query(sql: str) -> list[dict]:
    """Executes the slq queary on the database as givn in the argument"""

    sql_lower = sql.lower()

    if not sql_lower.startswith("select"):

        if sql_lower.startswith("insert") or sql_lower.startswith("update") or sql_lower.startswith("delete") or sql_lower.startswith("drop"):

            return [{
                "status" : "error",
                "message" : "This database is READ-ONLY."
            }]

        else:
            return [{
                "status" : "error",   
                "message" : "Please check the spellings"
            }]
    try:
        cursor.execute(sql)

        rows = cursor.fetchall()

        # print("Result:\n", rows)
        # print(cursor.description)

        column_names = []
        for tup in cursor.description:
            column_names.append(tup[0])
        # print(column_names)
        
        result = []
        for row in rows:
            result.append(dict(zip(column_names, row)))

        return result
    
    except Exception as e:
        # print(e)
        return [{
            "status" : "error",
            "message" : str(e)
        }]

# print(execute_query("DROP table customers"))
# print(execute_query("SELCTE * FROM customers"))
# print(execute_query("SELECT * FROM customer"))
# execute_query("SELECT * FROM customers")

# Result: 
# rows = [(1, 'Alice', 'Ahmedabad'), (2, 'Bob', 'Surat'), (3, 'Charlie', 'Rajkot'), (4, 'David', 'Ahmedabad')]
# column_names = ['customer_id', 'name', 'city'] 

if __name__ == "__main__":
    mcp.run()