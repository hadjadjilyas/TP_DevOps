from app.model import Person, Product, Order
from app.services import PersonService, ProductService, OrderService


class PersonController:
    def __init__(self):
        self.service = PersonService()

    def greet(self, person: Person) -> str:
        return self.service.greet(person)


class ProductController:
    def __init__(self):
        self.service = ProductService()

    def price_with_tax(self, product: Product, tax: float = 0.2) -> float:
        return self.service.price_with_tax(product, tax)


class OrderController:
    def __init__(self):
        self.service = OrderService()

    def summary(self, order: Order, tax: float = 0.2) -> str:
        total = self.service.order_total(order, tax)
        return f"Total: {total:.2f}"
