def calculator(a,op,b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "division by zero not allowed"
        return a / b
    elif op == "%":
        return a % b
    elif op == "**":
        return a ** b
    else:
        return "Invalid operator"
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    while True:
         a = get_number("enter a number:")
         op = input("enter a op:").strip()
         b = get_number("enter a number:")
         print("result:",calculator(a,op,b))
         again = input("do you want to continue? (y/n):").strip().lower()
         if again != "y":
            print("thank you for using it.")
            break
if __name__ == "__main__":
    main()
