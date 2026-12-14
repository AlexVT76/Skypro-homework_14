import pytest

from src.product import BaseProduct, LawnGrass, Product, Smartphone


def test_product_initialization(sample_product):
    assert sample_product.name == "Чайник"
    assert sample_product.description == "Электрический чайник"
    assert sample_product.price == 2999.99
    assert sample_product.quantity == 10


def test_product_different_values():
    product = Product(name="Тостер", description="Компактный тостер", price=1999.00, quantity=8)
    assert product.name == "Тостер"
    assert product.price == 1999.00
    assert product.quantity == 8


def test_price_getter():
    p = Product("Телефон", "Смартфон", 50000.0, 5)
    assert p.price == 50000.0


def test_price_setter_positive():
    p = Product("Телефон", "Смартфон", 50000.0, 5)
    p.price = 60000.0
    assert p.price == 60000.0


def test_price_setter_zero():
    p = Product("Телефон", "Смартфон", 50000.0, 5)
    p.price = 0
    assert p.price == 50000.0  # цена не изменилась


def test_price_setter_negative():
    p = Product("Телефон", "Смартфон", 50000.0, 5)
    p.price = -100.0
    assert p.price == 50000.0  # цена не изменилась


def test_price_setter_message(capsys):
    p = Product("Телефон", "Смартфон", 50000.0, 5)
    capsys.readouterr()  # сбрасываем вывод создания объекта
    p.price = -100.0
    captured = capsys.readouterr()
    assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"


def test_new_product_from_dict():
    data = {"name": "Телефон", "description": "Смартфон", "price": 50000.0, "quantity": 5}
    p = Product.new_product(data)
    assert isinstance(p, Product)
    assert p.name == "Телефон"
    assert p.description == "Смартфон"
    assert p.price == 50000.0
    assert p.quantity == 5


def test_new_product_no_duplicate():
    existing = [Product("Телефон", "Смартфон", 50000.0, 5)]
    data = {"name": "Ноутбук", "description": "Игровой", "price": 80000.0, "quantity": 2}
    p = Product.new_product(data, existing)
    assert isinstance(p, Product)
    assert p.name == "Ноутбук"
    assert len(existing) == 1


def test_new_product_duplicate_merges_quantity():
    existing = [Product("Телефон", "Смартфон", 50000.0, 5)]
    data = {"name": "Телефон", "description": "Смартфон", "price": 55000.0, "quantity": 3}
    p = Product.new_product(data, existing)
    assert p is existing[0]
    assert p.quantity == 8
    assert p.price == 55000.0


def test_new_product_duplicate_keeps_higher_price():
    existing = [Product("Телефон", "Смартфон", 60000.0, 5)]
    data = {"name": "Телефon", "description": "Смартфон", "price": 55000.0, "quantity": 3}
    data["name"] = "Телефон"
    p = Product.new_product(data, existing)
    assert p.quantity == 8
    assert p.price == 60000.0


def test_product_str():
    p = Product("Телефон", "Смартфон", 50000.0, 5)
    assert str(p) == "Телефон, 50000.0 руб. Остаток: 5 шт."


def test_product_str_example_from_task():
    p = Product("Лего", "Конструктор", 80.0, 15)
    assert str(p) == "Лего, 80.0 руб. Остаток: 15 шт."


def test_product_add():
    a = Product("Яблоко", "Зелёное", 100.0, 10)
    b = Product("Груша", "Жёлтая", 200.0, 2)
    assert a + b == 1400


def test_product_add_returns_number():
    p1 = Product("Яблоко", "", 10.0, 5)
    p2 = Product("Груша", "", 20.0, 3)
    assert isinstance(p1 + p2, (int, float))


def test_product_add_wrong_type_raises():
    p = Product("Яблоко", "", 10.0, 5)
    with pytest.raises(TypeError):
        p + 100


def test_smartphone_is_product_subclass(smartphone):
    assert isinstance(smartphone, Product)


def test_smartphone_new_attributes(smartphone):
    assert smartphone.efficiency == "A17 Pro"
    assert smartphone.model == "15 Pro"
    assert smartphone.memory == 256
    assert smartphone.color == "черный"


def test_smartphone_inherited_attributes(smartphone):
    assert smartphone.name == "iPhone 15"
    assert smartphone.description == "Смартфон Apple"
    assert smartphone.price == 90_000
    assert smartphone.quantity == 5


def test_smartphone_str(smartphone):
    assert str(smartphone) == "iPhone 15, 90000 руб. Остаток: 5 шт."


def test_lawn_grass_is_product_subclass(grass):
    assert isinstance(grass, Product)


def test_lawn_grass_new_attributes(grass):
    assert grass.country == "Россия"
    assert grass.germination_period == 14
    assert grass.color == "зеленый"


def test_lawn_grass_inherited_attributes(grass):
    assert grass.name == "Мятлик"
    assert grass.description == "Газонная трава"
    assert grass.price == 500
    assert grass.quantity == 20


def test_smartphone_is_product_subclass(smartphone):
    assert isinstance(smartphone, Product)
    assert isinstance(smartphone, BaseProduct)


def test_smartphone_new_attributes(smartphone):
    assert smartphone.efficiency == "A17 Pro"
    assert smartphone.model == "15 Pro"
    assert smartphone.memory == 256
    assert smartphone.color == "черный"


def test_smartphone_inherited_attributes(smartphone):
    assert smartphone.name == "iPhone 15"
    assert smartphone.description == "Смартфон Apple"
    assert smartphone.price == 90_000
    assert smartphone.quantity == 5


def test_smartphone_str(smartphone):
    assert str(smartphone) == "iPhone 15, 90000 руб. Остаток: 5 шт."


def test_lawn_grass_is_product_subclass(grass):
    assert isinstance(grass, Product)
    assert isinstance(grass, BaseProduct)


def test_lawn_grass_new_attributes(grass):
    assert grass.country == "Россия"
    assert grass.germination_period == 14
    assert grass.color == "зеленый"


def test_lawn_grass_inherited_attributes(grass):
    assert grass.name == "Мятлик"
    assert grass.description == "Газонная трава"
    assert grass.price == 500
    assert grass.quantity == 20


def test_creation_info_printed_for_product(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)
    captured = capsys.readouterr()
    assert "Создан объект: Product(" in captured.out
    assert "'Продукт1'" in captured.out


def test_creation_info_printed_for_smartphone(capsys):
    Smartphone("iPhone 15", "Смартфон Apple", 90_000, 5, "A17 Pro", "15 Pro", 256, "черный")
    captured = capsys.readouterr()
    assert "Создан объект: Smartphone(" in captured.out
    assert "'A17 Pro'" in captured.out


def test_repr_contains_class_name_and_params(smartphone):
    r = repr(smartphone)
    assert r.startswith("Smartphone(")
    assert "iPhone 15" in r


def test_product_zero_quantity_raises_value_error():

    with pytest.raises(ValueError) as exc_info:
        Product("Товар", "Описание", 100.0, 0)
    assert str(exc_info.value) == "Товар с нулевым количеством не может быть добавлен"


def test_smartphone_zero_quantity_raises():

    with pytest.raises(ValueError):
        Smartphone(
            name="iPhone",
            description="Смартфон",
            price=100000.0,
            quantity=0,
            efficiency="высокая",
            model="15",
            memory=256,
            color="чёрный",
        )


def test_lawn_grass_zero_quantity_raises():

    with pytest.raises(ValueError):
        LawnGrass(
            name="Трава",
            description="Газонная",
            price=500.0,
            quantity=0,
            country="Россия",
            germination_period=14,
            color="зелёный",
        )


def test_product_valid_creation():

    p = Product("Чай", "Чёрный листовой", 300.0, 5)
    assert p.name == "Чай"
    assert p.quantity == 5
    assert p.price == 300.0


def test_product_add_returns_total_cost():

    p1 = Product("Кофе", "Арабика", 500.0, 2)
    p2 = Product("Какао", "Порошок", 300.0, 3)
    # (500 * 2) + (300 * 3) = 1000 + 900 = 1900
    assert p1 + p2 == 1900.0


def test_product_add_different_classes_raises_type_error():

    p = Product("Товар", "Описание", 100.0, 1)
    s = Smartphone("Смартфон", "Описание", 20000.0, 1, "высокая", "X", 128, "белый")
    with pytest.raises(TypeError):
        _ = p + s
