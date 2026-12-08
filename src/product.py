from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Абстрактный базовый класс продукта."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self._price = price
        self.quantity = quantity

    @property
    @abstractmethod
    def price(self) -> float:
        """Цена продукта."""

    @price.setter
    @abstractmethod
    def price(self, new_price: float) -> None:
        """Установка цены."""

    @abstractmethod
    def __add__(self, other: "BaseProduct") -> float:
        """Сложение продуктов одного класса."""

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление продукта."""

    @classmethod
    @abstractmethod
    def new_product(cls, data: dict, products: list | None = None) -> "BaseProduct":
        """Создание продукта из словаря данных."""


class MixinPrintInfo:
    """Миксин, печатающий информацию о создании объекта."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(f"Создан объект: {self!r}")

    def __repr__(self) -> str:
        params = ", ".join(repr(value) for value in self.__dict__.values())
        return f"{self.__class__.__name__}({params})"


class Product(MixinPrintInfo, BaseProduct):
    """Класс продукта магазина."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        super().__init__(name, description, price, quantity)

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        self._price = new_price

    @classmethod
    def new_product(cls, data: dict, products: list | None = None) -> "Product":
        if products is not None:
            for product in products:
                if product.name == data["name"]:
                    product.quantity += data["quantity"]
                    if data["price"] > product.price:
                        product.price = data["price"]
                    return product
        return cls(
            name=data["name"],
            description=data["description"],
            price=data["price"],
            quantity=data["quantity"],
        )

    def __add__(self, other: "Product") -> float:
        if type(self) is not type(other):
            raise TypeError("Складывать можно только товары одного класса")
        return self.price * self.quantity + other.price * other.quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."


class Smartphone(Product):
    """Класс смартфона."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: str,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def __repr__(self) -> str:
        return (
            f"Smartphone(name={self.name!r}, description={self.description!r}, "
            f"price={self._price}, quantity={self.quantity}, "
            f"efficiency={self.efficiency!r}, model={self.model!r}, "
            f"memory={self.memory}, color={self.color!r})"
        )


class LawnGrass(Product):
    """Класс газонной травы."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: int,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def __repr__(self) -> str:
        return (
            f"LawnGrass(name={self.name!r}, description={self.description!r}, "
            f"price={self._price}, quantity={self.quantity}, "
            f"country={self.country!r}, germination_period={self.germination_period}, "
            f"color={self.color!r})"
        )
