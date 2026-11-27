from abc import ABC, abstractmethod


class BehaviorStrategy(ABC):  #абстрактная стратегия поведения
    @abstractmethod
    def act(self, name): pass


class MeowStrategy(BehaviorStrategy):  #мяукать
    def act(self, name):
        print(f"{name}: Мяу!")


class FlyStrategy(BehaviorStrategy):  #взлететь
    def act(self, name):
        print(f"{name} взлетает")


class Animal:  #базовый класс животного
    def __init__(self, name, behavior: BehaviorStrategy):
        self.name = name
        self.behavior = behavior

    def set_behavior(self, behavior: BehaviorStrategy):
        self.behavior = behavior

    def perform(self):
        self.behavior.act(self.name)


class Cat(Animal):  #кошка
    def __init__(self, name):
        super().__init__(name, MeowStrategy())


class Bird(Animal):  #птица
    def __init__(self, name):
        super().__init__(name, FlyStrategy())


cat = Cat("Барсик")
bird = Bird("Кеша")
cat.perform()
bird.perform()
