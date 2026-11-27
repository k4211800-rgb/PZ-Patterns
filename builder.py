from enum import Enum


class Pizza:  #класс пиццы
    def __init__(self):
        self.name = None  #название пиццы
        self.dough = None  #тесто
        self.sauces = []  #соусы
        self.cheeses = []  #сыры
        self.toppings = []  #добавки

    #метод для строкового представления объекта
    def __str__(self):
        return (f"Пицца {self.name}: (тесто={self.dough}, "
                f"соусы={self.sauces}, сыры={self.cheeses}, добавки={self.toppings})")


class Dough(Enum):  #перечисление видов теста
    THIN = "тонкое",
    THICK = "толстое",
    WHOLE_GRAIN = "цельнозерновое",


class Sauce(Enum):  #перечисление видов соуса
    TOMATO = "томатный",
    CREAM = "сливочный",
    BARBECUE = "барбекю",
    PESTO = "песто",


class Cheese(Enum):  #перечисление видов сыра
    MOZZARELLA = "моцарелла",
    PARMESAN = "пармезан",
    CHEDDAR = "чеддер",
    DORBLU = "дорблю",


class Topping(Enum):  #перечисление видов добавок
    MUSHROOMS = "грибы",
    PEPPERONI = "пепперони",
    TOMATOES = "помидоры",
    OLIVES = "оливки",


class PizzaBuilder:  #класс постройщика пицц
    def __init__(self):
        self.pizza = Pizza()  #пицца для настройки

    def set_name(self, name):  #установить название пиццы
        self.pizza.name = name
        return self  #обязательно нужно вернуть текущий экземпляр PizzaBuilder

    def build_dough(self, dough):  #выбрать тесто для пиццы
        self.pizza.dough = dough
        return self

    def build_sauces(self, sauces):  #выбрать несколько соусов
        self.pizza.sauces.extend(sauces)
        return self

    def build_cheeses(self, cheeses):  #выбрать несколько сыров
        self.pizza.cheeses.extend(cheeses)
        return self

    def build_toppings(self, toppings):  #прибавить добавок
        self.pizza.toppings.extend(toppings)
        return self

    def bake(self):  #запечь пиццу (вернуть объект пиццы)
        return self.pizza


#создаём свою пиццу
pizza = (PizzaBuilder().set_name("Пепперони барбекю")
         .build_dough(Dough.THIN)
         .build_sauces([Sauce.BARBECUE])
         .build_cheeses([Cheese.MOZZARELLA])
         .build_toppings([Topping.PEPPERONI, Topping.OLIVES])
         .bake()
         )
print(pizza)

#пицца «4 сыра»
four_cheese = (PizzaBuilder().set_name("4 сыра")
               .build_dough(Dough.THIN)
               .build_sauces([Sauce.CREAM, Sauce.PESTO])
               .build_cheeses([Cheese.MOZZARELLA, Cheese.PARMESAN, Cheese.CHEDDAR, Cheese.DORBLU])
               .bake()
               )
print(four_cheese)
