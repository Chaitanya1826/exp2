# File input (multiple sets) - reads many lines from input_multi.txt (one set per line)
from final_quadratic import solve_quadratic

def main():
    try:
        with open('input_multi.txt', 'r') as f:
            lines = [ln.strip() for ln in f if ln.strip()]
    except FileNotFoundError:
        print('input_multi.txt not found. Create it with lines: a b c')
        return
    for i, line in enumerate(lines, 1):
        parts = line.split()
        if len(parts) < 3:
            print(f'Line {i} invalid (need 3 numbers): {line}')
            continue
        a, b, c = map(float, parts[:3])
        print(f'[{i}] Equation: {a}x^2 + ({b})x + ({c}) = 0')
        print('    ' + solve_quadratic(a, b, c))

if __name__ == '__main__':
    main()
