from abc import ABC, abstractmethod

from src.product import Product


class BaseInfo(ABC):
    """Абстрактный класс с общими атрибутами имени и описания."""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление."""


class Category(BaseInfo):
    """Класс категории товаров."""

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: list | None = None):
        super().__init__(name, description)
        self.__products = []

        if products:
            for product in products:
                self.add_product(product)

        Category.category_count += 1

    def add_product(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise TypeError(
                "В категорию можно добавлять только объекты класса Product "
                "и его наследников"
            )
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        result = ""
        for product in self.__products:
            result += f"{str(product)}\n"
        return result

    @property
    def products_list(self) -> list[Product]:
        return self.__products

    def middle_price(self) -> float:
        """Средний ценник товаров категории. Для пустой категории возвращает 0."""
        try:
            total = sum(product.price for product in self.__products)
            return total / len(self.__products)
        except ZeroDivisionError:
            return 0.0

    def __str__(self) -> str:
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def __repr__(self) -> str:
        return f"Category(name={self.name!r}, description={self.description!r})"


class Order(BaseInfo):
    """Класс заказа: один товар, количество и итоговая стоимость."""

    def __init__(self, name: str, description: str, product: Product, quantity: int):
        if not isinstance(product, Product):
            raise TypeError("В заказ можно добавить только объект класса Product")
        super().__init__(name, description)
        self.product = product
        self.quantity = quantity

    @property
    def total_cost(self) -> float:
        return self.product.price * self.quantity

    def __str__(self) -> str:
        return (
            f"Заказ «{self.name}»: {self.product.name}, "
            f"{self.quantity} шт. на сумму {self.total_cost} руб."
        )