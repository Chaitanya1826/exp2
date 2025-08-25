# File input (single set) - reads a b c from input.txt
from final_quadratic import solve_quadratic

def main():
    try:
        with open('input.txt', 'r') as f:
            line = f.readline().strip()
    except FileNotFoundError:
        print('input.txt not found. Create a file named input.txt with: a b c')
        return
    if not line:
        print('input.txt is empty. Put: a b c')
        return
    parts = line.split()
    if len(parts) < 3:
        print('input.txt must contain three numbers: a b c')
        return
    a, b, c = map(float, parts[:3])
    print(f'Equation: {a}x^2 + ({b})x + ({c}) = 0')
    print(solve_quadratic(a, b, c))

if __name__ == '__main__':
    main()
