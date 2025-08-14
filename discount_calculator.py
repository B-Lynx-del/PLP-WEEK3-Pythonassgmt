def calculate_discount(price, discount_percent):
    """
    Calculates the discounted price if discount is 20% or more.
    Otherwise, returns the original price.

    Parameters:
    price (float): Original price of the item
    discount_percent (float): Discount percentage

    Returns:
    float: Final price after applying discount (if applicable)
    """
    if discount_percent >= 20:
        discounted_price = price * (1 - discount_percent / 100)
        return discounted_price
    else:
        return price

# Prompt user for input
try:
    price = float(input("Enter the original price: "))
    discount = float(input("Enter the discount percentage: "))

    # Call the function and display the result
    final_price = calculate_discount(price, discount)
    print(f"The final price is: {final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount.")
