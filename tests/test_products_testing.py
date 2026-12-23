import pytest

from products import Product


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
