from app.controller import PersonController, ProductController, OrderController
from app.model import Person, Product, Order


def test_person_greet():
    pc = PersonController()
    p = Person("Bob")
    assert pc.greet(p) == "Bonjour, Bob!"


def test_product_price_with_tax():
    prod = Product("Pen", 2.50)
    ctrl = ProductController()
    assert ctrl.price_with_tax(prod, tax=0.2) == 3.0


def test_order_summary():
    p1 = Product("A", 1.00)
    p2 = Product("B", 2.00)
    order = Order([p1, p2])
    oc = OrderController()
    assert oc.summary(order, tax=0.1) == "Total: 3.30"
