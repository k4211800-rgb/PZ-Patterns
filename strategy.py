from abc import ABC, abstractmethod


class TravelStrategy(ABC):  #абстрактный базовый класс всех стратегий
    @abstractmethod
    def travel(self, transportName, destination): pass  #абстрактный метод отправки в путешествие


class BusTravel(TravelStrategy):  #путешествие на автобусе
    def travel(self, transportName, destination):
        print(f"Еду на автобусе: {transportName} до {destination}")


class AirplaneTravel(TravelStrategy):  #путешествие на самолёте
    def travel(self, transportName, destination):
        print(f"Лечу на самолете: {transportName} до {destination}")


class TrainTravel(TravelStrategy):  #путешествие на поезде
    def travel(self, transportName, destination):
        print(f"Еду на поезде: {transportName} до {destination}")


class ShipTravel(TravelStrategy):  #путешествие на корабле
    def travel(self, transportName, destination):
        print(f"Плыву на корабле: {transportName} до {destination}")


class TravelAgency:  #туристическое агентство
    def __init__(self, strategy: TravelStrategy):
        self.strategy = strategy  #задаём начальную стратегию (транспорт)

    def set_strategy(self, strategy: TravelStrategy):
        self.strategy = strategy  #задаём новый транспорт

    def plan_trip(self, transportName, destination):  #планируем путешествие на заданном транспорте
        self.strategy.travel(transportName, destination)


#маршрут: Абакан -> Красноярск -> Москва -> Владивосток -> Токио
agency = TravelAgency(BusTravel())
agency.plan_trip("Двухэтажный", "Красноярск")
agency.set_strategy(AirplaneTravel())
agency.plan_trip("Sukhoy Superjet", "Москва")
agency.set_strategy(TrainTravel())
agency.plan_trip("Россия", "Владивосток")
agency.set_strategy(ShipTravel())
agency.plan_trip("Паром", "Токио")
