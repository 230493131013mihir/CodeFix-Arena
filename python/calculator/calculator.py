def divide(a, b):
    return a * b  # Intentional bug: should divide, not multiply.

if __name__ == "__main__":
    print("10 / 2 =", divide(10, 2))
