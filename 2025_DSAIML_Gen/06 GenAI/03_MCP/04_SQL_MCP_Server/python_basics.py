"""
a = int(input("a = "))
b = int(input("b = "))

print("Division (a/b) =", a/b)

try:
    print("Division (a/b) =", a/b)
except ZeroDivisionError:
    print("Can't divide by zero, try again...")
"""

"""
try:
    a = int(input("a = "))
    b = int(input("b = "))
    print("Division (a/b) =", a/b)
except ZeroDivisionError:
    print("Can't divide by zero, try again...")
except ValueError:
    print("Please enter integers only, try again.")
finally:
    print("Thanks for using our program!")
"""
"""
while True:
    try:
        a = int(input("a = "))
        b = int(input("b = "))
        print("Division (a/b) =", a/b)
        q = input('Enter "x" to exit, anything else to repeat: ').lower()
        if q == "x":
            break
    except:
        print("Something went wrong, please try again...")
"""
"""
while True:
    try:
        a = int(input("a = "))
        b = int(input("b = "))
        print("Division (a/b) =", a/b)
        q = input('Enter "x" to exit, anything else to repeat: ').lower()
        if q == "x":
            break
    except Exception as e:
        # print("Something went wrong, please try again...")
        print(e)
        
"""

# Zip function
# p = [1, 2, 3]
# q = ["a", "b", "c"]

# obj = zip(p, q)
# print(list(obj))
# print(dict(obj))

rows = [(1, 'Alice', 'Ahmedabad'), (2, 'Bob', 'Surat'), (3, 'Charlie', 'Rajkot'), (4, 'David', 'Ahmedabad')]
column_names = ['customer_id', 'name', 'city']

result = []
for row in rows:
    # print(row)
    # print(dict(zip(column_names, row)))
    result.append(dict(zip(column_names, row)))