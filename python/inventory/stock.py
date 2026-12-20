def can_fulfil_order(stock, quantity):
    return stock <= quantity  # Intentional bug: comparison is reversed.

if __name__ == "__main__":
    print("Can fulfil order:", can_fulfil_order(20, 5))
