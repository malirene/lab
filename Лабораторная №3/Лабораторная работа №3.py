from abc import ABC, abstractmethod

#Singleton
class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.currency = "RUB"
            cls._instance.tax_rate = 0.20
        return cls._instance

    def set_currency(self, currency: str) -> None:
        self.currency = currency

# Factory method

class Transport(ABC):

    @abstractmethod
    def deliver(self, order_id: int) -> None:
        pass


class BikeCourier(Transport):
    def deliver(self, order_id: int) -> None:
        print(f"Заказ #{order_id} доставляется велокурьером по городу.")


class DeliveryTruck(Transport):
    def deliver(self, order_id: int) -> None:
        print(f"Заказ #{order_id} отправлен грузовиком на дальний склад.")


class Logistics(ABC):
    """Абстрактный создатель, объявляющий фабричный метод."""

    @abstractmethod
    def create_transport(self) -> Transport:
        pass

    def plan_delivery(self, order_id: int) -> None:
        transport = self.create_transport()
        transport.deliver(order_id)


class CityLogistics(Logistics):
    def create_transport(self) -> Transport:
        return BikeCourier()


class IntercityLogistics(Logistics):
    def create_transport(self) -> Transport:
        return DeliveryTruck()

# Abstract factory

class Cup(ABC):
    @abstractmethod
    def fill(self) -> None:
        pass
    
class Plate(ABC):
    @abstractmethod
    def serve(self) -> None:
        pass

class CeramicCup(Cup):
    def fill(self) -> None:
        print("Наливаем кофе в керамическую кружку.")

class PorcelainPlate(Plate):
    def serve(self) -> None:
        print("Подаём десерт на фарфоровой тарелке.")

class PaperCup(Cup):
    def fill(self) -> None:
        print("Наливаем кофе в бумажный стаканчик с крышкой.")

class CardboardBox(Plate):
    def serve(self) -> None:
        print("Упаковываем десерт в картонную коробку.")

class TablewareFactory(ABC):
 
    @abstractmethod
    def create_cup(self) -> Cup:
        pass

    @abstractmethod
    def create_plate(self) -> Plate:
        pass


class DineInFactory(TablewareFactory):
    def create_cup(self) -> Cup:
        return CeramicCup()

    def create_plate(self) -> Plate:
        return PorcelainPlate()

class TakeawayFactory(TablewareFactory):
    def create_cup(self) -> Cup:
        return PaperCup()

    def create_plate(self) -> Plate:
        return CardboardBox()

class CafeOrder:

    def __init__(self, factory: TablewareFactory) -> None:
        self._cup = factory.create_cup()
        self._plate = factory.create_plate()

    def serve_order(self) -> None:
        self._cup.fill()
        self._plate.serve()

# Builder
class Burger:

    def __init__(self) -> None:
        self.bun: str = ""
        self.patty: str = ""
        self.sauce: str = ""
        self.cheese: bool = False

    def __str__(self) -> str:
        cheese_str = "с сыром" if self.cheese else "без сыра"
        return f"Бургер: булочка [{self.bun}], котлета [{self.patty}], соус [{self.sauce}], {cheese_str}"

class BurgerBuilder(ABC):

    @abstractmethod
    def reset(self) -> None:
        pass

    @abstractmethod
    def add_bun(self) -> None:
        pass

    @abstractmethod
    def add_patty(self) -> None:
        pass

    @abstractmethod
    def add_sauce(self) -> None:
        pass

    @abstractmethod
    def add_cheese(self) -> None:
        pass

    @abstractmethod
    def get_result(self) -> Burger:
        pass


class ClassicBurgerBuilder(BurgerBuilder):

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._burger = Burger()

    def add_bun(self) -> None:
        self._burger.bun = "бриошь с кунжутом"

    def add_patty(self) -> None:
        self._burger.patty = "говяжья"

    def add_sauce(self) -> None:
        self._burger.sauce = "фирменный гриль"

    def add_cheese(self) -> None:
        self._burger.cheese = True

    def get_result(self) -> Burger:
        burger = self._burger
        self.reset()
        return burger

class ChefDirector:

    def __init__(self, builder: BurgerBuilder) -> None:
        self._builder = builder

    def make_full_burger(self) -> None:
        self._builder.add_bun()
        self._builder.add_patty()
        self._builder.add_sauce()
        self._builder.add_cheese()

    def make_diet_burger(self) -> None:
        self._builder.add_bun()
        self._builder.add_patty()

#Демонстрация
if __name__ == "__main__":
    print("SINGLETON")
    config1 = AppConfig()
    config2 = AppConfig()
    config1.set_currency("USD")
    print(f"Валюта из config2: {config2.currency}")
    print(f"Это один и тот же объект? -> {config1 is config2}\n")

    print("FACTORY METHOD")
    city_delivery = CityLogistics()
    intercity_delivery = IntercityLogistics()
    city_delivery.plan_delivery(101)
    intercity_delivery.plan_delivery(102)
    print()

    print("ABSTRACT FACTORY")
    print("Клиент ест в зале:")
    dine_in_order = CafeOrder(DineInFactory())
    dine_in_order.serve_order()

    print("Клиент берёт с собой:")
    takeaway_order = CafeOrder(TakeawayFactory())
    takeaway_order.serve_order()
    print()

    print("BUILDER")
    builder = ClassicBurgerBuilder()
    chef = ChefDirector(builder)

    chef.make_full_burger()
    full_burger = builder.get_result()
    print(full_burger)

    chef.make_diet_burger()
    diet_burger = builder.get_result()
    print(diet_burger)
