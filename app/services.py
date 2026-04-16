from app.model import Person, Product, Order


class PersonService:
    def greet(self, person: Person) -> str:
        return f"Bonjour, {person.get_name()}!"


class ProductService:
    def price_with_tax(self, product: Product, tax: float = 0.2) -> float:
        return round(product.get_price() * (1 + tax), 2)


class OrderService:
    def order_total(self, order: Order, tax: float = 0.2) -> float:
        total = 0.0
        for p in order.get_items():
            total += p.get_price() * (1 + tax)
        return round(total, 2)
