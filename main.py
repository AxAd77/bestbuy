import products
import store

SEPARATOR_WIDTH = 30


def list_products(store_instance):
    """Display all active products in the store."""

    products_in_store = store_instance.get_all_products()

    for product in products_in_store:
        product.show()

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

    print()
    shopping_list = []

    while True:
        product_number = input(
            "Which product # do you want to order? " "(Press Enter to finish): "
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

            print()

        except ValueError:
            print("Please enter a valid number.\n")

    if shopping_list:
        try:
            total_price = store_instance.order(shopping_list)
            print(SEPARATOR_WIDTH * "*")
            print(f"Order made! Total payment: ${total_price}")
            print(SEPARATOR_WIDTH * "*")

        except ValueError as error:
            print(
                f"Order could not be completed. "
                f"Previous items may already have been purchased. Error: {error}\n"
            )


def start(store_instance):
    """Run the main menu and handle user selections."""

    while True:
        print("Welcome to Best Buy!")
        print(SEPARATOR_WIDTH * "-")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        print()
        choice = input("Please choose an option: ")
        print()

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
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
