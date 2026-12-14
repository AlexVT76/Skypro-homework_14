import pytest

from src.category import Category, Order
from src.product import LawnGrass, Product, Smartphone


def test_category_initialization_with_products(sample_category_with_products):
    cat = sample_category_with_products
    assert cat.name == "Бытовая техника"
    assert cat.description == "Техника для дома"

    assert cat.products.count("\n") == 2

    assert "Чайник" in cat.products
    assert "Утюг" in cat.products


def test_category_empty_initialization(empty_category):
    cat = empty_category
    assert cat.name == "Электроника"
    assert cat.products == ""


def test_total_products_count():
    p1 = Product("Чайник", "Электрический", 2999.99, 10)
    p2 = Product("Утюг", "Паровой", 3499.50, 5)
    p3 = Product("Тостер", "Компактный", 1999.00, 8)

    cat1 = Category("Бытовая техника", "Для дома", [p1, p2])
    cat2 = Category("Мелкая бытовая", "Компактные приборы", [p3])

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_total_categories_count_increments():
    Category("Категория 1", "Первая категория", [])
    Category("Категория 2", "Вторая категория", [])
    Category("Категория 3", "Третья категория", [])

    assert Category.category_count == 3
    assert Category.product_count == 0


def test_private_products_not_accessible():
    cat = Category("Фрукты", "Свежие фрукты")
    with pytest.raises(AttributeError):
        _ = cat.__products


def test_add_product():
    cat = Category("Фрукты", "Свежие фрукты")
    p = Product("Яблоко", "Зелёное", 10.0, 5)
    cat.add_product(p)
    assert "Яблоко, 10.0 руб. Остаток: 5 шт.\n" in cat.products


def test_add_product_returns_none():
    cat = Category("Фрукты", "Свежие фрукты")
    p = Product("Яблоко", "Зелёное", 10.0, 5)
    assert cat.add_product(p) is None


def test_add_product_increments_product_count():
    cat = Category("Фрукты", "Свежие фрукты")
    assert Category.product_count == 0
    cat.add_product(Product("Яблоко", "Зелёное", 10.0, 5))
    assert Category.product_count == 1
    cat.add_product(Product("Груша", "Жёлтая", 20.0, 3))
    assert Category.product_count == 2


def test_product_count_shared_between_categories():
    cat1 = Category("Фрукты", "Свежие фрукты")
    cat2 = Category("Овощи", "Свежие овощи")
    cat1.add_product(Product("Яблоко", "Зелёное", 10.0, 5))
    cat2.add_product(Product("Морковь", "Оранжевая", 15.0, 10))
    assert Category.product_count == 2


def test_add_product_with_list_in_init():
    products = [
        Product("Яблоко", "Зелёное", 10.0, 5),
        Product("Груша", "Жёлтая", 20.0, 3),
    ]
    cat = Category("Фрукты", "Свежие фрукты", products)
    assert Category.product_count == 2
    assert "Яблоко" in cat.products
    assert "Груша" in cat.products


def test_products_getter_single_product():
    cat = Category("Фрукты", "Свежие фрукты")
    cat.add_product(Product("Яблоко", "Зелёное", 10.0, 5))
    assert cat.products == "Яблоко, 10.0 руб. Остаток: 5 шт.\n"


def test_products_getter_multiple_products():
    cat = Category("Фрукты", "Свежие фрукты")
    cat.add_product(Product("Яблоко", "Зелёное", 10.0, 5))
    cat.add_product(Product("Груша", "Жёлтая", 20.0, 3))
    expected = "Яблоко, 10.0 руб. Остаток: 5 шт.\n" "Груша, 20.0 руб. Остаток: 3 шт.\n"
    assert cat.products == expected


def test_products_getter_empty_category():
    cat = Category("Фрукты", "Свежие фрукты")
    assert cat.products == ""


def test_products_getter_reflects_price_change():
    cat = Category("Фрукты", "Свежие фрукты")
    p = Product("Яблоко", "Зелёное", 10.0, 5)
    cat.add_product(p)
    p.price = 15.0
    assert "Яблоко, 15.0 руб. Остаток: 5 шт.\n" in cat.products


def test_products_getter_reflects_quantity_change():
    cat = Category("Фрукты", "Свежие фрукты")
    p = Product("Яблоко", "Зелёное", 10.0, 5)
    cat.add_product(p)
    Product.new_product({"name": "Яблоко", "description": "Зелёное", "price": 12.0, "quantity": 3}, cat.products_list)
    assert "Яблоко, 12.0 руб. Остаток: 8 шт.\n" in cat.products


def test_category_str_counts_total_quantity():
    cat = Category("Бытовая техника", "Техника для дома")
    cat.add_product(Product("Чайник", "Электрический", 2999.99, 10))
    cat.add_product(Product("Утюг", "Паровой", 3499.5, 5))
    assert str(cat) == "Бытовая техника, количество продуктов: 15 шт."


def test_category_str_empty():
    cat = Category("Электроника", "Гаджеты")
    assert str(cat) == "Электроника, количество продуктов: 0 шт."


def test_category_str_example_from_task():
    cat = Category("Смартфоны", "")
    for _ in range(200):
        cat.add_product(Product("Телефон", "", 1000.0, 1))
    assert str(cat) == "Смартфоны, количество продуктов: 200 шт."


def test_add_product_to_category(category, product):
    category.add_product(product)
    assert category.products_list[0] is product


def test_add_inheritors_to_category(category, smartphone, grass):
    category.add_product(smartphone)
    category.add_product(grass)
    assert len(category.products_list) == 2


def test_add_str_to_category_raises(category):
    with pytest.raises(TypeError):
        category.add_product("строка вместо товара")


def test_add_dict_to_category_raises(category):
    with pytest.raises(TypeError):
        category.add_product({"name": "не продукт"})


def test_product_count_not_incremented_on_error(category):
    before = Category.product_count
    with pytest.raises(TypeError):
        category.add_product(123)
    assert Category.product_count == before


def test_order_total_cost(smartphone):
    order = Order("Покупка iPhone", "Заказ смартфона", smartphone, 2)
    assert order.total_cost == 180_000


def test_order_accepts_inheritors(grass):
    order = Order("Заказ травы", "Описание", grass, 5)
    assert order.total_cost == 2_500


def test_order_rejects_not_product():
    with pytest.raises(TypeError):
        Order("Покупка", "Описание", "не товар", 1)


def test_order_str(smartphone):
    order = Order("Покупка iPhone", "Заказ смартфона", smartphone, 2)
    assert str(order) == "Заказ «Покупка iPhone»: iPhone 15, 2 шт. на сумму 180000 руб."


def test_category_empty_middle_price():

    category = Category("Пустая", "Нет товаров", [])
    assert category.middle_price() == 0.0


def test_category_middle_price_with_products():

    category = Category("Электроника", "Техника", [])
    p1 = Product("Наушники", "Беспроводные", 5000.0, 10)
    p2 = Product("Колонка", "Bluetooth", 3000.0, 5)
    category.add_product(p1)
    category.add_product(p2)
    # (5000 + 3000) / 2 = 4000
    assert category.middle_price() == 4000.0


def test_category_middle_price_single_product():
    """Если товар один, middle_price равен его цене."""
    category = Category("Одиночка", "Один товар", [])
    category.add_product(Product("Клавиатура", "Механическая", 7000.0, 3))
    assert category.middle_price() == 7000.0


def test_category_add_product_type_check():

    category = Category("Товары", "Разные", [])
    with pytest.raises(TypeError) as exc_info:
        category.add_product("не товар")
    assert "В категорию можно добавлять только объекты класса Product" in str(exc_info.value)


def test_order_total_cost_calculation():

    product = Product("Мышь", "Беспроводная", 2500.0, 10)
    order = Order("Заказ 1", "Мышки", product, 3)
    # 2500 * 3 = 7500
    assert order.total_cost == 7500.0


def test_order_invalid_product_raises_type_error():

    with pytest.raises(TypeError) as exc_info:
        Order("Заказ", "Описание", "не товар", 1)
    assert "В заказ можно добавить только объект класса Product" in str(exc_info.value)
