import products
import store


# Setup initial stock of inventory
product_list = [
    products.Product("MacBook Air M2", price=1450, quantity=100),
    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
    products.Product("Google Pixel 7", price=500, quantity=250),
]

best_buy = store.Store(product_list)


def start(best_buy):
    while True:
        print("\nWelcome to Best Buy!")
        print()
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        print(30 * "-")

        choice = input("Please choose an option: ")

        if choice == "1":
            products_in_store = best_buy.get_all_products()

            for product in products_in_store:
                product.show()

        elif choice == "2":
            total_quantity = best_buy.get_total_quantity()
            print(f"Total of {total_quantity} items in store")

        elif choice == "3":
            active_products = best_buy.get_all_products()

            for index, product in enumerate(active_products, start=1):
                print(f"{index}. ", end="")
                product.show()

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
                        print("Invalid product number.")
                        continue

                    quantity = int(input("What amount do you want? "))

                    shopping_list.append(
                        (active_products[product_index], quantity)
                    )

                except ValueError:
                    print("Please enter a valid number.")

            if shopping_list:
                try:
                    total_price = best_buy.order(shopping_list)
                    print(f"Order made! Total payment: ${total_price}")
                except ValueError as error:
                    print(f"Order failed: {error}")

        elif choice == "4":
            print("Bye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    start(best_buy)
