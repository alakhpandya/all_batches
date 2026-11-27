def add_numbers(a: int, b: int, offset: int=0) -> int:
    """
    Adds two numbers
    """
    return offset + a + b

def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact = fact * i
    return fact

if __name__ == "__main__":
    x = 20
    y = -50
    ans = add_numbers(x, y)
    print("Answer =", ans)

    z = 100
    ans = add_numbers(x, y, z)
    print("Answer =", ans)

    n = int(input())
    ans = factorial(n)
    print("Answer =", ans)
    print("Name:", __name__)