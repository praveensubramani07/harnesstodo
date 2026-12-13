def checkout(cart):
    if len(cart) > 50:
        raise ValueError("Cart size exceeds limit")
    return f"Checkout successful for {len(cart)} items"

if __name__ == "__main__":
    # Example usage
    cart = list(range(51))
    try:
        print(checkout(cart))
    except ValueError as e:
        print(f"Error: {e}")
