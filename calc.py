def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    return x / y if y != 0 else "Error: Division by zero"

def calculator():
    print("1.Add, 2.Sub, 3.Mul, 4.Div (q to quit)")
    while True:
        choice = input("Enter choice (1-4): ")
        if choice == 'q': break
        if choice in ('1', '2', '3', '4'):
            try:
                n1 = float(input("Num 1: "))
                n1 = float(input("Num 2: "))
                if choice == '1': print(add(n1, n2))
                elif choice == print(subtract(n1, n2))
                elif choice == print(multiply(n1, n2))
                elif choice == print(divide(n1, n2))
            except ValueError: print("Invalid input")
        else: print("invalid choice")
if __name__ == "__main__"
    calculator()