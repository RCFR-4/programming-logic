# Read a product's name, price and discount percentage, calculate the discount amount and display it along with the product name and final price.

product = input("Enter the product name: ")
price = float(input("Enter the original price: "))
percentage = float(input("Enter the discount percentage: "))

discount = price * (percentage / 100)
final_price = price - discount

print(f"\nProduct: {product}")
print(f"Discount amount: R$ {discount:.2f}")
print(f"Final price: R$ {final_price:.2f}\n")