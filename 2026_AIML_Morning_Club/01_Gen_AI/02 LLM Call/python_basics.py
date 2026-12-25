"""
exp = input("Enter the mathematical expression you want to evaluate: ")

try:
    ans = eval(exp)
# except ZeroDivisionError:
#     ans = "Cannot divide by zero!"
# except TypeError:
#     ans = "Please enter a valid mathematical expression."

except:
    ans = "Something went wrong, please try again."

print(ans)
"""
# print(5 / 0)
"""
while True:
    print("Type 'x' to quit or enter a mathematical expression you want to evalueate:")
    
    # exp = input()
    # if exp.lower() == "x":
    #     break
    # ans = eval(exp)

    try:
        exp = input()
        ans = eval(exp)
    except Exception as e:
        # ans = "Something went wrong, please try again."
        ans = str(e)
    print("result =", ans)
"""


# --------------- Dictionary/jSon vs. String ---------------

d = {"expression": "500 - 150"}
s = '{"expression": "500 - 150"}'

print("Value of expression through d:", d["expression"])
# print("Value of expression through s:", s["expression"])

import json
j = json.loads('{"expression": "500 - 150"}')
print("\nDatatype of j:", type(j))
print("Value of expression through j:", j["expression"])