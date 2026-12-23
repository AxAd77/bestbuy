import pytest

from products import Product
from store import Store


def test_product_initialization():
    """Test product initialization with valid values."""

    product = Product("  MacBook Air  ", 19.99, 10)

    assert product.name == "MacBook Air"
    assert product.price == 19.99
    assert product.quantity == 10
    assert product.active is True


@pytest.mark.parametrize("name", ["", "   "])
def test_product_rejects_empty_name(name):
    """Test that empty product names are rejected."""

    with pytest.raises(ValueError):
        Product(name, 19.99, 10)


@pytest.mark.parametrize("price", [-5, "19.99", True])
def test_product_rejects_invalid_price(price):
    """Test that invalid prices are rejected."""

    with pytest.raises((ValueError, TypeError)):
        Product("MacBook Air", price, 10)


@pytest.mark.parametrize("quantity", [-3, 10.5, True])
def test_product_rejects_invalid_quantity(quantity):
    """Test that invalid quantities are rejected."""

    with pytest.raises((ValueError, TypeError)):
        Product("MacBook Air", 19.99, quantity)


@pytest.mark.parametrize("quantity", [-1, 10.5, "10", True])
def test_set_quantity_rejects_invalid_quantity(quantity):
    """Test that invalid quantities are rejected."""

    product = Product("MacBook Air", 19.99, 10)

    with pytest.raises((ValueError, TypeError)):
        product.set_quantity(quantity)

    assert product.quantity == 10


def test_set_quantity_deactivates_product_when_empty():
    """Test that setting quantity to zero deactivates the product."""

    product = Product("MacBook Air", 19.99, 10)

    product.set_quantity(0)

    assert product.quantity == 0
    assert product.is_active() is False


def test_order_with_valid_products():
    """Test that an order with valid products is completed."""

    product1 = Product("MacBook", 1000, 5)
    product2 = Product("Mouse", 50, 10)
    store = Store([product1, product2])

    total_price = store.order([(product1, 2), (product2, 3)])

    assert total_price == 2150
    assert product1.get_quantity() == 3
    assert product2.get_quantity() == 7


def test_order_is_atomic_when_product_is_invalid():
    """Test that stock remains unchanged if an order is invalid."""

    product1 = Product("MacBook", 1000, 5)
    product2 = Product("Mouse", 50, 2)
    store = Store([product1, product2])

    with pytest.raises(ValueError):
        store.order([(product1, 2), (product2, 5)])

    assert product1.get_quantity() == 5
    assert product2.get_quantity() == 2


def test_order_validates_combined_quantity():
    """Test that repeated products are validated using their combined quantity."""

    product = Product("MacBook", 1000, 5)
    store = Store([product])

    with pytest.raises(ValueError):
        store.order([(product, 3), (product, 3)])

    assert product.get_quantity() == 5
