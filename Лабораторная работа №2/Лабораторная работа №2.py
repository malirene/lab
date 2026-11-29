from abc import ABC, abstractmethod


#Интерфейсы

class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: "Unit") -> None:
        pass

class Moveable(ABC):
    @abstractmethod
    def move_to(self, new_x: int, new_y: int) -> None:
        pass


#Абстрактные базовые классы
#Класс для всех объектов на карте
class GameObject(ABC):
    def __init__(self, obj_id: int, name: str, x: int, y: int) -> None:
        self._id: int = obj_id
        self._name: str = name
        self._x: int = x
        self._y: int = y

    def get_id(self) -> int:
        return self._id

    def get_name(self) -> str:
        return self._name

    def get_x(self) -> int:
        return self._x

    def get_y(self) -> int:
        return self._y

    def __str__(self) -> str:
        return f"[{self._id}] {self._name} (координаты: {self._x}, {self._y})"


#Класс для живых юнитов

class Unit(GameObject, ABC):
    def __init__(self, obj_id: int, name: str, x: int, y: int, hp: float) -> None:
        super().__init__(obj_id, name, x, y)
        self._hp: float = max(0.0, hp)

    def is_alive(self) -> bool:
        return self._hp > 0

    def get_hp(self) -> float:
        return self._hp

    def receive_damage(self, damage: float) -> None:
        if damage <= 0:
            return
        self._hp = max(0.0, self._hp - damage)


class Archer(Unit, Attacker, Moveable):
    def __init__(self, obj_id: int, name: str, x: int, y: int, hp: float, bow_damage: float) -> None:
        super().__init__(obj_id, name, x, y, hp)
        self._bow_damage: float = bow_damage

    def attack(self, unit: Unit) -> None:
        if self.is_alive() and unit.is_alive():
            print(f"{self._name} выпускает стрелу в {unit.get_name()} (-{self._bow_damage} HP).")
            unit.receive_damage(self._bow_damage)
        else:
            print(f"Атака невозможна: {self._name} или {unit.get_name()} уже выбыли из боя.")

    def move_to(self, new_x: int, new_y: int) -> None:
        if not self.is_alive():
            print(f"{self._name} не может двигаться, так как здоровье на нуле.")
            return
        self._x = new_x
        self._y = new_y
        print(f"{self._name} перебежал на позицию ({self._x}, {self._y}).")


#Постройки

class Building(GameObject, ABC):
    def __init__(self, obj_id: int, name: str, x: int, y: int, built: bool = True) -> None:
        super().__init__(obj_id, name, x, y)
        self._built: bool = built

    def is_built(self) -> bool:
        return self._built

    def finish_construction(self) -> None:
        self._built = True


class Fort(Building, Attacker):
    def __init__(self, obj_id: int, name: str, x: int, y: int, artillery_damage: float, built: bool = True) -> None:
        super().__init__(obj_id, name, x, y, built)
        self._artillery_damage: float = artillery_damage

    def attack(self, unit: Unit) -> None:
        if not self.is_built():
            print(f"Крепость '{self._name}' ещё строится и не может вести огонь.")
            return
        if not unit.is_alive():
            print(f"Цель '{unit.get_name()}' уже уничтожена.")
            return

        print(f"Крепость '{self._name}' даёт залп из орудий по {unit.get_name()} (-{self._artillery_damage} HP).")
        unit.receive_damage(self._artillery_damage)


class MobileHouse(Building, Moveable):
    def __init__(self, obj_id: int, name: str, x: int, y: int, built: bool = True) -> None:
        super().__init__(obj_id, name, x, y, built)

    def move_to(self, new_x: int, new_y: int) -> None:
        if not self.is_built():
            print(f"Постройка '{self._name}' не завершена, перемещение запрещено.")
            return
        self._x = new_x
        self._y = new_y
        print(f"Дом на колёсах '{self._name}' передислоцирован в ({self._x}, {self._y}).")


#Демонстрация
if __name__ == "__main__":
    elf_archer = Archer(101, "Соколиный глаз", x=1, y=2, hp=90.0, bow_damage=30.0)
    enemy_archer = Archer(102, "Разбойник", x=8, y=8, hp=75.0, bow_damage=20.0)
    citadel = Fort(201, "Бастион", x=0, y=0, artillery_damage=55.0, built=False)
    wagon_house = MobileHouse(202, "Походный лагерь", x=4, y=4, built=False)

 
    print(f"Объект ID={elf_archer.get_id()}: {elf_archer.get_name()}, старт ({elf_archer.get_x()}, {elf_archer.get_y()})")
    print("-" * 50)


    citadel.attack(enemy_archer)          
    wagon_house.move_to(6, 7)             

    citadel.finish_construction()
    wagon_house.finish_construction()
    print(f"Крепость достроена: {citadel.is_built()}, Дом достроен: {wagon_house.is_built()}")
    print("-" * 50)


    for entity in (elf_archer, wagon_house):
        entity.move_to(5, 5)
    print("-" * 50)


    combat_units: list[Attacker] = [elf_archer, citadel]
    for unit in combat_units:
        unit.attack(enemy_archer)
        print(f"У {enemy_archer.get_name()} осталось {enemy_archer.get_hp()} HP (Жив: {enemy_archer.is_alive()})")

    print("-" * 50)


    enemy_archer.move_to(0, 0)           
    enemy_archer.attack(elf_archer)      
    elf_archer.attack(enemy_archer)    

