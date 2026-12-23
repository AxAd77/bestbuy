class Store:
    """Manage the products available in a store."""

    def __init__(self, products=None):
        """Initialize the store with an optional list of products."""

        if products is None:
            products = []

        self.products = list(products)

    def add_product(self, product):
        """Add a product to the store."""

        self.products.append(product)

    def remove_product(self, product):
        """Remove a product from the store.

        Raises ValueError if the product is not in the store.
        """
        self.products.remove(product)

    def get_total_quantity(self):
        """Return the total quantity of all active products."""

        total_quantity = 0

        for product in self.products:
            if product.is_active():
                total_quantity += product.get_quantity()

        return total_quantity

    def get_all_products(self):
        """Return a list of all active products."""

        active_products = []

        for product in self.products:
            if product.is_active():
                active_products.append(product)

        return active_products

    def order(self, shopping_list):
        """Validate and process an order atomically."""

        product_quantities = {}

        for product, quantity in shopping_list:
            product_quantities[product] = product_quantities.get(product, 0) + quantity

        for product, quantity in product_quantities.items():
            product.validate_purchase(quantity)

        total_price = 0

        for product, quantity in product_quantities.items():
            total_price += product.buy(quantity)

        return total_price
