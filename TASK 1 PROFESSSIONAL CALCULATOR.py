def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    if y == 0: return "Error! Division by zero."
    return x / y

def calculator():
    print("--- Codveda Task 1: Smart Calculator ---")
    num1 = float(input("ENTER FIRST NUMBER : "))
    num2 = float(input("ENTER SECOND  NUMBER: "))
    
    print("Operations: 1.Add, 2.Sub, 3.Mul, 4.Div")
    choice = input("Apni choice dalo (1/2/3/4): ")

    if choice == '1': print(f"Result: {add(num1, num2)}")
    elif choice == '2': print(f"Result: {subtract(num1, num2)}")
    elif choice == '3': print(f"Result: {multiply(num1, num2)}")
    elif choice == '4': print(f"Result: {divide(num1, num2)}")
    else: print("Invalid Input!")

if __name__ == "__main__":
    calculator()
