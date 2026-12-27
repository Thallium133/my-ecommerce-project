class Product:
    """Класс товара интернет-магазина."""

    def __init__(self, product_id: str, name: str, price: float, stock: int):
        if price < 0:
            raise ValueError("Цена товара не может быть отрицательной")
        if stock < 0:
            raise ValueError("Количество на складе не может быть отрицательным")
        if not product_id or not name:
            raise ValueError("ID и название товара обязательны")

        self.id = product_id
        self.name = name
        self.price = float(price)
        self.stock = int(stock)

    def __repr__(self) -> str:
        return f"Product(id='{self.id}', name='{self.name}', price={self.price}, stock={self.stock})"