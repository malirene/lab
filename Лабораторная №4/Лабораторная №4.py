from abc import ABC, abstractmethod
#стратегия
class DeliveryStrategy(ABC):
    @abstractmethod
    def calculate_cost(self, weight, distance):
        pass

class StandardPostStrategy(DeliveryStrategy):
    def calculate_cost(self, weight, distance):
        return 200.0 + weight * 15.0 + distance * 0.5

class CourierDeliveryStrategy(DeliveryStrategy):
    def calculate_cost(self, weight, distance):
        return 500.0 + weight * 30.0 + distance * 2.0

class PickupStrategy(DeliveryStrategy):
    def calculate_cost(self, weight, distance):
        return 0.0

class OrderDelivery:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def get_delivery_price(self, weight, distance):
        return self.strategy.calculate_cost(weight, distance)

order = OrderDelivery(StandardPostStrategy())
print(f"Почта: {order.get_delivery_price(2.5, 100)} руб.")

order.set_strategy(CourierDeliveryStrategy())
print(f"Курьер: {order.get_delivery_price(2.5, 100)} руб.")

order.set_strategy(PickupStrategy())
print(f"Самовывоз: {order.get_delivery_price(2.5, 100)} руб.")

#цепочка обязанностей
class SupportHandler(ABC):
    def __init__(self):
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler

    @abstractmethod
    def can_handle(self, level):
        pass

    def handle(self, level, text):
        if self.can_handle(level):
            print(f"{self.__class__.__name__} решил: {text}")
        elif self.next_handler:
            self.next_handler.handle(level, text)
        else:
            print(f"Некому решить: {text}")

class ChatBot(SupportHandler):
    def can_handle(self, level):
        return level == "basic"

class Operator(SupportHandler):
    def can_handle(self, level):
        return level == "technical"

class SeniorEngineer(SupportHandler):
    def can_handle(self, level):
        return level == "critical"

bot = ChatBot()
operator = Operator()
engineer = SeniorEngineer()

bot.set_next(operator).set_next(engineer)

bot.handle("basic", "Как сменить пароль")
bot.handle("technical", "Не грузится личный кабинет")
bot.handle("critical", "База данных недоступна")

#итератор
class Iterator(ABC):
    @abstractmethod
    def has_next(self):
        pass

    @abstractmethod
    def next(self):
        pass

class PlaylistIterator(Iterator):
    def __init__(self, tracks):
        self.tracks = tracks
        self.position = 0

    def has_next(self):
        return self.position < len(self.tracks)

    def next(self):
        if self.has_next():
            track = self.tracks[self.position]
            self.position += 1
            return track
        raise StopIteration("Треки закончились")

class Playlist:
    def __init__(self):
        self.tracks = []

    def add_track(self, track):
        self.tracks.append(track)

    def create_iterator(self):
        return PlaylistIterator(self.tracks)

playlist = Playlist()
playlist.add_track("The Neighbourhood — Sweater Weather")
playlist.add_track("The Neighbourhood — Afraid")
playlist.add_track("Chase Atlantic — Swim")

iterator = playlist.create_iterator()
while iterator.has_next():
    print(f"Играет: {iterator.next()}")


