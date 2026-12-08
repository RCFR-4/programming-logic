# Read a positive quantity of products to register, storing their names and prices in a dictionary. Use a registration function that rejects duplicate names and prices equal to or below zero, returning a boolean to indicate success or failure. Skip invalid registrations, use a separate function to display registered products and coordinate the program through a main function.

def register_product(products, name, price):
    if name in products or price <= 0:
        return False

    products[name] = price

    return True


def list_products(products):
    if len(products) == 0:
        print("No registered products")
    else:
        print("\nRegistered products:\n")

        for name, price in products.items():
            print(f"{name}: R$ {price:.2f}")


def main():
    quantity = int(input("Enter the quantity of products: "))

    if quantity <= 0:
        print("Invalid quantity")
    else:
        products = {}

        for i in range(quantity):
            name = input("\nName: ")
            price = float(input("Price: "))

            if register_product(products, name, price):
                print("Product registered")
            else:
                print("Invalid registration")

        list_products(products)


if __name__ == "__main__":
    main()