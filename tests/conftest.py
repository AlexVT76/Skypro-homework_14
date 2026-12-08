import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


@pytest.fixture
def sample_product():
    """Базовый товар для тестов."""
    return Product(name="Чайник", description="Электрический чайник", price=2999.99, quantity=10)


@pytest.fixture
def sample_category_with_products():
    cat = Category("Бытовая техника", "Техника для дома")
    cat.add_product(Product("Чайник", "Электрический", 2999.99, 10))
    cat.add_product(Product("Утюг", "Паровой", 3499.5, 5))
    return cat


@pytest.fixture
def empty_category():
    """Пустая категория (без товаров)."""
    return Category("Электроника", "Гаджеты и аксессуары")


@pytest.fixture(autouse=True)
def reset_category_counters():

    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture(autouse=True)
def reset_counters():

    Category.category_count = 0
    Category.product_count = 0
    yield


@pytest.fixture
def product() -> Product:
    return Product("Гвозди", "Строительные гвозди", 100, 500)


@pytest.fixture
def smartphone() -> Smartphone:
    return Smartphone(
        "iPhone 15",
        "Смартфон Apple",
        90_000,
        5,
        efficiency="A17 Pro",
        model="15 Pro",
        memory=256,
        color="черный",
    )


@pytest.fixture
def grass() -> LawnGrass:
    return LawnGrass(
        "Мятлик",
        "Газонная трава",
        500,
        20,
        country="Россия",
        germination_period=14,
        color="зеленый",
    )


@pytest.fixture
def category() -> Category:
    return Category("Сад и техника", "Всё для дома")
