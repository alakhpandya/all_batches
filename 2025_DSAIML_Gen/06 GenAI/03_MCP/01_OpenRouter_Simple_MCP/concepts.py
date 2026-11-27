"""
f = open("demo.txt", "r")

text = f.read()
print(text)

f.close()
"""

with open("demo.txt", "r") as f:     # same as writing: f = open("demo.txt", "r")
    text = f.read()
    print(text)

print("Thanks for using our program!")