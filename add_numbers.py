def add_two_numbers(a, b):
    """
    Function to add two numbers

    Args:
        a (int/float): First number
        b (int/float): Second number

    Returns:
        int/float: Sum of the two numbers
    """
    return a + b


def main():
    """Main function to demonstrate adding two numbers"""
    num1 = 10
    num2 = 20
    result = add_two_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")


if __name__ == "__main__":
    main()