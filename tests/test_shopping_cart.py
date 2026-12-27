import pytest
from src.product import Product
from src.shopping_cart import ShoppingCart


@pytest.fixture
def catalog():
    return {
        "prod_102": Product("prod_102", "Смартфон", 30000.0, 5),
        "prod_103": Product("prod_103", "Наушники", 5000.0, 10),
    }


@pytest.fixture
def cart(catalog):
    return ShoppingCart(catalog)


def test_add_product_success(cart):
    cart.add_product("prod_102", 2)
    assert cart.items == {"prod_102": 2}


def test_add_existing_product_increases_qty(cart):
    cart.add_product("prod_102", 2)
    cart.add_product("prod_102", 1)
    assert cart.items["prod_102"] == 3


def test_add_product_zero_or_negative(cart):
    with pytest.raises(ValueError, match="должно быть положительным"):
        cart.add_product("prod_102", 0)
    with pytest.raises(ValueError, match="должно быть положительным"):
        cart.add_product("prod_102", -2)


def test_add_nonexistent_product(cart):
    with pytest.raises(KeyError):
        cart.add_product("unknown_id", 1)


def test_add_product_exceeds_stock(cart):
    with pytest.raises(ValueError, match="Недостаточно товара"):
        cart.add_product("prod_102", 6)
    cart.add_product("prod_102", 3)
    with pytest.raises(ValueError, match="Недостаточно товара"):
        cart.add_product("prod_102", 3)


def test_remove_product_partial(cart):
    cart.add_product("prod_102", 4)
    is_fully_removed = cart.remove_product("prod_102", 2)
    assert is_fully_removed is False
    assert cart.items["prod_102"] == 2


def test_remove_product_full(cart):
    cart.add_product("prod_102", 3)
    is_fully_removed = cart.remove_product("prod_102", 3)
    assert is_fully_removed is True
    assert "prod_102" not in cart.items


def test_remove_product_invalid_cases(cart):
    with pytest.raises(ValueError, match="должно быть положительным"):
        cart.remove_product("prod_102", 0)

    with pytest.raises(KeyError):
        cart.remove_product("prod_102", 1)

    cart.add_product("prod_102", 2)
    with pytest.raises(ValueError, match="Нельзя удалить"):
        cart.remove_product("prod_102", 3)


def test_calculate_total_without_promo(cart):
    cart.add_product("prod_102", 2)
    cart.add_product("prod_103", 1)
    assert cart.calculate_total() == 65000.0


def test_calculate_total_with_promo(cart):
    cart.add_product("prod_102", 2)
    assert cart.calculate_total("SALE10") == 54000.0
    assert cart.calculate_total("SALE20") == 48000.0
    assert cart.calculate_total("VIP30") == 42000.0


def test_calculate_total_invalid_promo(cart):
    cart.add_product("prod_102", 1)
    with pytest.raises(ValueError, match="Неизвестный промокод"):
        cart.calculate_total("INVALID")