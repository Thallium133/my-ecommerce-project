from typing import Dict, Optional
from src.product import Product


class ShoppingCart:
    """Корзина покупателя."""

    def __init__(self, catalog: Optional[Dict[str, Product]] = None):
        self.catalog: Dict[str, Product] = catalog if catalog is not None else {}
        self.items: Dict[str, int] = {}

    def add_product(self, product_id: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Количество добавляемого товара должно быть положительным")

        if product_id not in self.catalog:
            raise KeyError(f"Товар с ID '{product_id}' не найден в каталоге")

        product = self.catalog[product_id]
        current_in_cart = self.items.get(product_id, 0)
        new_total = current_in_cart + quantity

        if new_total > product.stock:
            raise ValueError(
                f"Недостаточно товара '{product.name}' на складе. "
                f"Доступно: {product.stock}, в корзине уже: {current_in_cart}, запрошено: {quantity}"
            )

        self.items[product_id] = new_total

    def remove_product(self, product_id: str, quantity: int) -> bool:
        if quantity <= 0:
            raise ValueError("Количество для удаления должно быть положительным")

        if product_id not in self.items:
            raise KeyError(f"Товар с ID '{product_id}' отсутствует в корзине")

        current_qty = self.items[product_id]
        if quantity > current_qty:
            raise ValueError(
                f"Нельзя удалить {quantity} шт., в корзине только {current_qty} шт."
            )

        if quantity == current_qty:
            del self.items[product_id]
            return True

        self.items[product_id] = current_qty - quantity
        return False

    def calculate_total(self, promo_code: Optional[str] = None) -> float:
        total = 0.0
        for product_id, qty in self.items.items():
            product = self.catalog[product_id]
            total += product.price * qty

        if promo_code:
            discounts = {
                "SALE10": 0.10,
                "SALE20": 0.20,
                "VIP30": 0.30,
            }
            if promo_code not in discounts:
                raise ValueError(f"Неизвестный промокод: '{promo_code}'")
            discount_rate = discounts[promo_code]
            total = total * (1 - discount_rate)

        return round(total, 2)