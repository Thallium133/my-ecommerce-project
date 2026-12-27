import pytest
from src.product import Product


def test_product_creation_success():
    product = Product("prod_102", "Смартфон", 50000.0, 10)
    assert product.id == "prod_102"
    assert product.name == "Смартфон"
    assert product.price == 50000.0
    assert product.stock == 10
    assert "prod_102" in repr(product)


def test_product_negative_price():
    with pytest.raises(ValueError, match="Цена товара не может быть отрицательной"):
        Product("prod_1", "Чехол", -100, 5)


def test_product_negative_stock():
    with pytest.raises(ValueError, match="Количество на складе не может быть отрицательным"):
        Product("prod_1", "Чехол", 500, -1)


def test_product_empty_id_or_name():
    with pytest.raises(ValueError, match="ID и название товара обязательны"):
        Product("", "Чехол", 500, 5)
    with pytest.raises(ValueError, match="ID и название товара обязательны"):
        Product("prod_1", "", 500, 5)