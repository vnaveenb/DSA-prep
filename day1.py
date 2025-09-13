def print1():
    print("learing python function")

def user_input():
    user_name = input("Enter your name:")
    print(f"Hello, {user_name}!")
    print("Hello, "+user_name+"!")

def num_input():
    num= int(input("Please enter a number:"))
    print(f"The number you entered is: {num}")

def print_sum():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    sum = num1 + num2
    print(f"Sum: {sum}")

def print_sign():
    num = int(input("Enter a number: "))
    if num > 0:
        print("The number is positive.")
    elif num < 0:
        print("The number is negative.")
    elif num == 0:
        print("The number is zero.")

def match_case():
    value = int(input("Enter a number: "))
    match value:
        case 1:
            print("You entered one.")
        case 2:
            print("You entered two.")
        case 3:
            print("You entered three.")
        case _:
            print("You entered a number other than one, two, or three.")

def main():
    match_case()


if __name__ == "__main__":
    main()