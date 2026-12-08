# Read a positive quantity of products to register, storing their names as dictionary keys and their prices and stock quantities as tuples. Reject duplicate names, prices equal to or below zero and negative stock quantities. Skip invalid registrations and display each product's name, price, quantity and stock value, the number of registered products and the total stock value.

quantity = int(input("How many products do you want to register: "))

if quantity <= 0:
    print("Invalid quantity")
else:
    products = {}

    for i in range(quantity):
        print(f"\nProduct {i + 1}")

        name = input("Name: ")
        price = float(input("Price: "))
        stock = int(input("Stock quantity: "))

        if name in products:
            print("Product already registered")
            continue

        if price <= 0 or stock < 0:
            print("Invalid values")
            continue

        products[name] = (price, stock)

    total_stock_value = 0

    for name, data in products.items():
        price, stock = data

        product_value = price * stock
        total_stock_value += product_value

        print(f"\n{name}")
        print(f"Unit price: R$ {price:.2f}")
        print(f"Stock quantity: {stock}")
        print(f"Stock value: R$ {product_value:.2f}")

    print(f"\nTotal registered products: {len(products)}")
    print(f"Total stock value: R$ {total_stock_value:.2f}")