from app.model import Person
from app.controller import PersonController
from app.view import ConsoleView


def main():
    p = Person("Alice")
    greeting = PersonController().greet(p)
    ConsoleView().show(greeting)


if __name__ == "__main__":
    main()
