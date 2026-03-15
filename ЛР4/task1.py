# Базовый класс - Автомобиль
class Automobile:
    """Базовый класс для всех автомобилей."""

    def __init__(self, brand: str, model: str, year: int) -> None:
        """
        Инициализация автомобиля.

        :param brand: Марка автомобиля
        :param model: Модель автомобиля
        :param year: Год выпуска
        """
        self.brand = brand
        self.model = model
        self._year = year  # непубличный - год выпуска нельзя изменить

    def start_engine(self) -> str:
        """Запуск двигателя."""
        return f"{self.brand} {self.model}: двигатель запущен"

    def stop_engine(self) -> str:
        """Остановка двигателя."""
        return f"{self.brand} {self.model}: двигатель остановлен"

    def __str__(self) -> str:
        """Строковое представление для пользователя."""
        return f"{self.brand} {self.model} ({self._year})"

    def __repr__(self) -> str:
        """Техническое представление объекта."""
        return f"Automobile(brand='{self.brand}', model='{self.model}', year={self._year})"


# Дочерний класс - Легковой автомобиль
class PassengerCar(Automobile):
    """Легковой автомобиль."""

    def __init__(self, brand: str, model: str, year: int, num_seats: int) -> None:
        """
        :param num_seats: Количество мест
        """
        super().__init__(brand, model, year)
        self.num_seats = num_seats

    def __repr__(self) -> str:
        """Перегруженный метод repr."""
        return f"PassengerCar('{self.brand}', '{self.model}', {self._year}, seats={self.num_seats})"

    def __str__(self) -> str:
        """Перегруженный метод str."""
        return f"Легковой: {self.brand} {self.model} ({self._year}), мест: {self.num_seats}"


# Дочерний класс - Грузовой автомобиль
class TruckCar(Automobile):
    """Грузовой автомобиль."""

    def __init__(self, brand: str, model: str, year: int, capacity: int) -> None:
        """
        :param capacity: Грузоподъёмность (кг)
        """
        super().__init__(brand, model, year)
        self._capacity = capacity  # непубличный - грузоподъёмность фиксирована

    def __repr__(self) -> str:
        """Перегруженный метод repr."""
        return f"TruckCar('{self.brand}', '{self.model}', capacity={self._capacity})"

    def load_cargo(self, weight: int) -> str:
        """
        Загрузка груза.

        :param weight: Вес груза (кг)
        """
        if weight <= self._capacity:
            return f"Груз {weight} кг загружен"
        return f"Превышена грузоподъёмность! Максимум: {self._capacity} кг"


# Базовый класс - Хвойные деревья
class ConiferousTree:
    """Базовый класс для хвойных деревьев."""

    def __init__(self, name: str, height: float) -> None:
        """
        :param name: Название дерева
        :param height: Высота (м)
        """
        self.name = name
        self.height = height

    def grow(self, amount: float = 0.5) -> str:
        """
        Рост дерева.

        :param amount: Прирост в метрах
        """
        self.height += amount
        return f"{self.name} выросло на {amount} м"

    def __str__(self) -> str:
        return f"{self.name}, высота: {self.height} м"

    def __repr__(self) -> str:
        return f"ConiferousTree(name='{self.name}', height={self.height})"


# Дочерний класс - Сосна
class Pine(ConiferousTree):
    """Сосна."""

    def __init__(self, name: str, height: float, needle_length: float) -> None:
        """
        :param needle_length: Длина хвои (см)
        """
        super().__init__(name, height)
        self.needle_length = needle_length

    def __str__(self) -> str:
        """Перегруженный метод str."""
        return f"Сосна {self.name}, высота: {self.height} м, хвоя: {self.needle_length} см"

    def __repr__(self) -> str:
        """Перегруженный метод repr."""
        return f"Pine('{self.name}', {self.height}, needle={self.needle_length})"


# Базовый класс - Социальные сети
class SocialNetwork:
    """Базовый класс для социальных сетей."""

    def __init__(self, name: str, users_count: int) -> None:
        """
        :param name: Название сети
        :param users_count: Количество пользователей
        """
        self.name = name
        self._users_count = users_count  # непубличный - прямое изменение нежелательно

    def add_user(self) -> str:
        """Добавить пользователя."""
        self._users_count += 1
        return f"Новый пользователь добавлен. Всего: {self._users_count}"

    def remove_user(self) -> str:
        """Удалить пользователя."""
        if self._users_count > 0:
            self._users_count -= 1
            return f"Пользователь удалён. Осталось: {self._users_count}"
        return "Нет пользователей для удаления"

    def __str__(self) -> str:
        return f"{self.name}: {self._users_count} пользователей"

    def __repr__(self) -> str:
        return f"SocialNetwork(name='{self.name}', users={self._users_count})"


# Дочерний класс - VK
class VK(SocialNetwork):
    """Социальная сеть VK."""

    def __init__(self, name: str, users_count: int, has_music: bool) -> None:
        """
        :param has_music: Доступна ли музыка
        """
        super().__init__(name, users_count)
        self.has_music = has_music

    def __repr__(self) -> str:
        """Перегруженный метод repr."""
        return f"VK('{self.name}', users={self._users_count}, music={self.has_music})"

    def play_music(self) -> str:
        """Воспроизведение музыки."""
        if self.has_music:
            return "Музыка воспроизводится в VK"
        return "Музыка недоступна"


# Дочерний класс - Facebook
class Facebook(SocialNetwork):
    """Социальная сеть Facebook."""

    def __init__(self, name: str, users_count: int, marketplace: bool) -> None:
        """
        :param marketplace: Доступен ли маркетплейс
        """
        super().__init__(name, users_count)
        self.marketplace = marketplace

    def __repr__(self) -> str:
        """Перегруженный метод repr."""
        return f"Facebook('{self.name}', marketplace={self.marketplace})"

    def buy_item(self, item: str) -> str:
        """
        Покупка товара.

        :param item: Название товара
        """
        if self.marketplace:
            return f"Товар '{item}' куплен через Facebook Marketplace"
        return "Marketplace недоступен"


if __name__ == "__main__":
    print("=== Автомобили ===")
    car = PassengerCar("Toyota", "Camry", 2022, 5)
    print(car)
    print(repr(car))
    print(car.start_engine())

    truck = TruckCar("Volvo", "FH16", 2021, 20000)
    print(truck.load_cargo(15000))

    print("\n=== Деревья ===")
    pine = Pine("Сибирская", 15, 7)
    print(pine)
    print(pine.grow())

    print("\n=== Социальные сети ===")
    vk = VK("VKontakte", 100000000, True)
    print(vk.add_user())
    print(vk.play_music())

    fb = Facebook("Facebook", 2000000000, True)
    print(fb.buy_item("Ноутбук"))

