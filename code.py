def factorial(n):
    """
    Calculate the factorial of a non-negative integer n.
    """
    if n < 0:
        raise ValueError("Input must be non-negative.")
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

def main():
    try:
        number = int(input("Enter a number: "))
        print(f"The factorial of {number} is {factorial(number)}")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
