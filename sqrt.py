import sys

def sqrt(x):
    """Compute the square root of a non-negative number using the Newton-Raphson method.
    Args:
        x (float): A non-negative number to compute the square root of.
    Returns:
        The square root of x.
    """
    if x < 0:
        raise ValueError("Cannot compute the square root of a negative number.")
    
    gues = x
    i = 0
    while gues * gues != x and i < 20:
        gues = (gues + x / gues) / 2.0
        i += 1
    
    return gues

def main():
    
    try:
        print(sqrt(9))
        print(sqrt(2))
        print(sqrt(-1))
        print("Dit wordt nooit afgedrukt.")
        
    except ValueError as e:
        print(f"Value error: {e}", file=sys.stderr)
        print("Cannot compute the square root of a negative number.")

    print("De uitvoering gaat hier normaal verder.")

if __name__ == "__main__":
    main()