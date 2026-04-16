class Person:
    def __init__(self, name: str):
        self.name = name

    def get_name(self) -> str:
        return self.name


class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = float(price)

    def get_price(self) -> float:
        return self.price


class Order:
    def __init__(self, items: list):
        self.items = list(items)

    def get_items(self) -> list:
        return self.items

    def total_price(self) -> float:
        return sum(p.get_price() for p in self.items)
