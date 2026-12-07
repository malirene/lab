from abc import ABC, abstractmethod

#прокси
class VideoService(ABC):
    @abstractmethod
    def watch(self, video_name):
        pass
class RealVideoService(VideoService):
    def watch(self, video_name):
        print(f"Воспроизведение видео: {video_name}")
class AgeRestrictedVideoProxy(VideoService):
    def __init__(self, user_age):
        self.real_service = RealVideoService()
        self.user_age = user_age

    def watch(self, video_name):
        if self.user_age >= 18:
            self.real_service.watch(video_name)
        else:
            print(f"Доступ запрещён: видео '{video_name}' доступно только с 18 лет.")
kid_service = AgeRestrictedVideoProxy(14)
adult_service = AgeRestrictedVideoProxy(25)

kid_service.watch("Фильм ужасов")
adult_service.watch("Фильм ужасов")

#мост
class Color(ABC):
    @abstractmethod
    def apply_color(self):
        pass
class BlackColor(Color):
    def apply_color(self):
        return "чёрного цвета"

class BlueColor(Color):
    def apply_color(self):
        return "синего цвета"
class Shape(ABC):
    def __init__(self, color):
        self.color = color

    @abstractmethod
    def draw(self):
        pass
class Circle(Shape):
    def draw(self):
        print(f"Рисуем круг {self.color.apply_color()}")

class Square(Shape):
    def draw(self):
        print(f"Рисуем квадрат {self.color.apply_color()}")


black = BlackColor()
blue = BlueColor()

black_circle = Circle(black)
blue_square = Square(blue)

black_circle.draw()
blue_square.draw()

#адаптер
class AmericanWeatherSensor:
    def get_temp_fahrenheit(self):
        return 77.0
class WeatherService(ABC):
    @abstractmethod
    def get_temp_celsius(self):
        pass
class WeatherAdapter(WeatherService):
    def __init__(self, sensor):
        self.sensor = sensor

    def get_temp_celsius(self):
        fahrenheit = self.sensor.get_temp_fahrenheit()
        return round((fahrenheit - 32) * 5 / 9, 1)

sensor = AmericanWeatherSensor()
weather = WeatherAdapter(sensor)
print(f"Температура на улице: {weather.get_temp_celsius()} °C")


