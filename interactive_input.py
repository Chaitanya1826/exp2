# Interactive version - keyboard input with validation
from final_quadratic import solve_quadratic

def ask_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number, try again.")

def main():
    print("Interactive Quadratic Solver - enter coefficients a, b, c")
    a = ask_float("a = ")
    b = ask_float("b = ")
    c = ask_float("c = ")
    print(f"Equation: {a}x^2 + ({b})x + ({c}) = 0")
    print(solve_quadratic(a, b, c))

if __name__ == '__main__':
    main()
