import products
import store


def start(store_instance):
    while True:
        print("Welcome to Best Buy!")
        print(30 * "-")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        print()
        choice = input("Please choose an option: ")
        print()

        if choice == "1":
            products_in_store = store_instance.get_all_products()

            for product in products_in_store:
                product.show()

            print()

        elif choice == "2":
            total_quantity = store_instance.get_total_quantity()
            print(f"Total of {total_quantity} items in store")
            print()

        elif choice == "3":
            active_products = store_instance.get_all_products()

            for index, product in enumerate(active_products, start=1):
                print(f"{index}. ", end="")
                product.show()

            print()
            shopping_list = []

            while True:
                product_number = input(
                    "Which product # do you want to order? "
                    "(Enter 0 to finish): "
                )

                if product_number == "0":
                    break

                try:
                    product_index = int(product_number) - 1

                    if product_index < 0 or product_index >= len(active_products):
                        print("Invalid product number.\n")
                        continue

                    quantity = int(input("What amount do you want? "))

                    shopping_list.append(
                        (active_products[product_index], quantity)
                    )

                    print()

                except ValueError:
                    print("Please enter a valid number.\n")

            if shopping_list:
                try:
                    total_price = store_instance.order(shopping_list)
                    print(30 * "*")
                    print(f"Order made! Total payment: ${total_price}")
                    print(30 * "*")
                except ValueError as error:
                    print(f"Order failed: {error}\n")

        elif choice == "4":
            print("Bye!\n")
            break

        else:
            print("Invalid choice. Please try again.\n")


def main():
    # Setup initial stock of inventory
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]

    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
