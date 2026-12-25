a = "This works best for a 'string' with no line breaks"
# b = "But it cannot handle line breaks.
# We cannot have a multi-line string this way."

b = """This can be used instead when you have a string with line break(s).
This type of strings are also called "Docstring"
Because they are mostly used to provide documentation (description) of 
functions, classes etc.
"""

# print(eval("3 + 5"))
# print(eval("3 / 5"))
# print(eval("3 - 5"))


def calculator(expression):
    # ans = eval(expression)

    try:
        ans = eval(expression)

    # except ZeroDivisionError:
    #     ans = None
    #     print("You can't divide by 0!")
    # except TypeError:
    #     ans = None
    #     print("Please enter numbers only. Don't mix strings with numbers.")

    # except:
    #     ans = None
    #     print("Sorry, something went wrong. Please try again.")
    except Exception as e:
        print(e)

    return ans

"""
while True:
    try:
        user_inp = input("Enter a mathematical expression: ")   # 4 + 3

        if user_inp.lower() == "x":
            break
        
        print("Ans =", calculator(user_inp))
    # except:
    #     print("Sorry, something went wrong. Please try again.")

    except Exception as e:
        print(e)

    finally:
        print("This part of the code will run, no matter what.")
"""

text = "Welcome the 2026_DSAIML_General batch. In this batch we are studying Generative AI early in the morning!"
# split_result = text.split("e")
# split_result = text.split("_")
# split_result = text.split(" ")
split_result = text.split()
# print(split_result)
# print(type(split_result))

# sliced_list = split_result[ 2 : 10 ]
# sliced_list = split_result[ : 10 ]
sliced_list = split_result[ 5 :  ]
# print(sliced_list)

# result = "-".join(sliced_list)
# result = "_".join(sliced_list)
# result = "\t".join(sliced_list)
result = " ".join(sliced_list)
# print(result)


# =================== Dictionary/jSon Vs. String ===================
d = {"expression" : "500-150"}

s = '{"expression" : "500-150"}'
print("Datatype of d:", type(d))
print("Datatype of s:", type(s))

print("\nValue of expression from d:", d["expression"])
# print("Value of expression from s:", s["expression"])

import json

j = json.loads(s)
print("Datatype of j:", type(j))
print("\nValue of expression from j:", j["expression"])
