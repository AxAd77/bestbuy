class Product:
    """Represent a product available for purchase."""

    def __init__(self, name, price, quantity):
        """Initialize a product with its name, price, and quantity."""

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty.")

        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Price must be a number.")
        if price < 0:
            raise ValueError("Price cannot be negative.")

        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.name = name.strip()
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self):
        """Return the current product quantity."""

        return self.quantity

    def set_quantity(self, quantity):
        """Update the product quantity and deactivate it if empty."""

        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer.")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        """Return whether the product is active."""

        return self.active

    def activate(self):
        """Activate the product."""

        self.active = True

    def deactivate(self):
        """Deactivate the product."""

        self.active = False

    def show(self):
        """Display the product information."""

        product_info = (
            f"{self.name}, Price: {self.price}, " f"Quantity: {self.quantity}"
        )
        print(product_info)

    def validate_purchase(self, quantity):
        """Validate a purchase without changing the product stock."""

        if not self.active:
            raise ValueError("Product is not active.")
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Purchase quantity must be an integer.")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be positive.")
        if quantity > self.quantity:
            raise ValueError("Not enough products in stock.")

    def buy(self, quantity):
        """Purchase the specified quantity and return the total price."""

        self.validate_purchase(quantity)

        total_price = self.price * quantity
        self.set_quantity(self.quantity - quantity)

        return total_price
