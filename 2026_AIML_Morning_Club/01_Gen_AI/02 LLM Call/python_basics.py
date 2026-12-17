print("Python Calculator")
print("Type 'exit' to quit")
while True:
    num1 = input("Enter first number: ")
    if num1.lower() == "exit":
        print("...Exiting the calculator")
        break
    num1 = float(num1)
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    if op == "+":
        print("Result:", num1 + num2)
    elif op == "-":
        print("Result:", num1 - num2)
    elif op == "*":
        print("Result:", num1 * num2)
    elif op == "/":
        if num2 == 0:
            print("Cannot divide by zero")
        else:
            print("Result:", num1 / num2)
    else:
        print("Invalid.")