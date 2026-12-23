import products
import store

MENU_SEPARATOR_WIDTH = 10
SHORT_SEPARATOR_WIDTH = 6
ORDER_SEPARATOR_WIDTH = 30


def list_products(store_instance):
    """Display all active products in the store."""

    products_in_store = store_instance.get_all_products()

    for product in products_in_store:
        product.show()

    print(SHORT_SEPARATOR_WIDTH * "-")
    print()


def show_total(store_instance):
    """Display the total quantity of active products."""

    total_quantity = store_instance.get_total_quantity()
    print(f"Total of {total_quantity} items in store")
    print()


def make_order(store_instance):
    """Collect customer input and process an order."""

    active_products = store_instance.get_all_products()

    for index, product in enumerate(active_products, start=1):
        print(f"{index}. ", end="")
        product.show()
    print(SHORT_SEPARATOR_WIDTH * "-")
    print()
    shopping_list = []

    while True:
        product_number = input(
            "Which product # do you want to order? (Press Enter to finish): "
        )

        if product_number == "":
            break

        try:
            product_index = int(product_number) - 1

            if product_index < 0 or product_index >= len(active_products):
                print("Invalid product number.\n")
                continue

            quantity = int(input("What amount do you want? "))

            shopping_list.append((active_products[product_index], quantity))
            print("Product added to list!")
            print()

        except ValueError:
            print("Please enter a valid number.\n")

    if shopping_list:
        try:
            total_price = store_instance.order(shopping_list)
            print(ORDER_SEPARATOR_WIDTH * "*")
            print(f"Order made! Total payment: ${total_price}")
            print(ORDER_SEPARATOR_WIDTH * "*")
            print()

        except ValueError as error:
            print(
                f"Order could not be completed. "
                f"Previous items may already have been purchased. Error: {error}\n"
            )


def start(store_instance):
    """Run the main menu and handle user selections."""

    print()

    while True:
        print("   Store Menu")
        print("   " + MENU_SEPARATOR_WIDTH * "-")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ")
        print(SHORT_SEPARATOR_WIDTH * "-")

        if choice == "1":
            list_products(store_instance)

        elif choice == "2":
            show_total(store_instance)

        elif choice == "3":
            make_order(store_instance)

        elif choice == "4":
            print("Bye!\n")
            break

        else:
            print("Invalid choice. Please try again.\n")


def main():
    """Initialize the store inventory and start the application."""

    product_list = [
        products.Product("1. MacBook Air M2", price=1450, quantity=100),
        products.Product("2. Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("3. Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
