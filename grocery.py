products = {}
orders = []
history = []

while True:
    print("\n1. Add Product")
    print("2. Search Product")
    print("3. Add Order")
    print("4. Process Order")
    print("5. View Products")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        code = input("Enter product code: ")

        if code in products:
            print("Product already exists")
        else:
            name = input("Enter product name: ")
            products[code] = name
            print("Product added")

    elif choice == "2":
        code = input("Enter product code: ")

        if code in products:
            print("Product:", products[code])
            history.append(code)
        else:
            print("Product not found")

    elif choice == "3":
        order = input("Enter order: ")
        orders.append(order)
        print("Order added")

    elif choice == "4":
        if len(orders) > 0:
            print("Order processed:", orders.pop(0))
        else:
            print("No orders")

    elif choice == "5":
        print("Products:")


    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice")