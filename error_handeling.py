def divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Error type: devision by zero.")


def get_num(n):
    while True:
        try:
            return int(input(n))

        except ValueError:
            print("Please insert an integer number.")


def main():
    try:
        num1 = get_num("Enter firs number: ")
        num2 = get_num("Enter second number: ")
        result = divide(num1, num2)
        print(result)

    except Exception as e:
        print(f"Error type is: {e}")

    finally:
        print("The program was successfully implemented!")

if __name__ == "__main__":
    main()
