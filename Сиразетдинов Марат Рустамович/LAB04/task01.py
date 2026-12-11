MAX_SPEED = 350.0
MAX_CAPACITY = 200


class Transport:
    """
    Базовый класс транспортного средства.

    Атрибуты:
        _speed (float): текущая скорость транспорта (км/ч).
        _capacity (int): вместимость транспорта (чел.).
    """

    def __init__(self, speed, capacity):
        """
        Инициализирует объект транспортного средства

        :param speed: скорость транспорта
        :param capacity: вместимость транспорта
        """
        self._speed = None
        self._capacity = None
        self.speed = speed
        self.capacity = capacity

    @property
    def speed(self):
        """
        Возвращает текущую скорость транспорта
        """
        return self._speed

    @speed.setter
    def speed(self, value):
        """
        Устанавливает скорость с проверкой диапазона от 1 до MAX_SPEED

        :param value: новое значение скорости
        :raises ValueError: если скорость не является числом или выходит за диапазон
        """
        if type(value) not in (int, float):
            raise ValueError('Скорость должна быть числом')
        if not (0 < value <= MAX_SPEED):
            raise ValueError(
                f'Скорость должна быть в диапазоне от 1 до {MAX_SPEED} км/ч'
            )
        self._speed = float(value)

    @property
    def capacity(self):
        """
        Возвращает текущую вместимость транспорта
        """
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        """
        Устанавливает вместимость с проверкой диапазона от 1 до MAX_CAPACITY

        :param value: новое значение вместимости
        :raises ValueError: если вместимость не целое число или выходит за диапазон
        """
        if type(value) is not int:
            raise ValueError('Вместимость должна быть целым числом')
        if not (0 < value <= MAX_CAPACITY):
            raise ValueError(f'Вместимость должна быть от 1 до {MAX_CAPACITY}')
        self._capacity = value

    def __str__(self):
        """
        Возвращает строку с основными характеристиками транспорта

        :return: строка с описанием
        """
        return (
            f'{self.__class__.__name__}: \nСкорость: {self.speed} км/ч \nВместимость: {self.capacity} чел.')

    def over_speedlimit(self, limit):
        """
        Проверяет, превышает ли скорость заданную отметку

        :param limit: порог скорости
        :return: True, если скорость выше лимита
        """
        return self.speed > limit

    @classmethod
    def from_dict(cls, d):
        """
        Создаёт объект из словаря

        :param d: словарь с ключами speed и capacity
        :return: новый объект Transport
        """
        return cls(d.get('speed'), d.get('capacity'))


class Bus(Transport):
    """
    Автобус — наследник Transport с поддержкой маршрута.

    Атрибуты:
        _speed (float): текущая скорость автобуса.
        _capacity (int): вместимость автобуса.
        _route (str): маршрут автобуса.
    """

    def __init__(self, speed, capacity, route):
        """
        Инициализирует объект автобуса

        :param speed: скорость
        :param capacity: вместимость
        :param route: маршрут автобуса
        """
        super().__init__(speed, capacity)
        self._route = None
        self.route = route

    @property
    def route(self):
        """
        Возвращает маршрут автобуса
        """
        return self._route

    @route.setter
    def route(self, value):
        """
        Устанавливает маршрут автобуса с проверкой на пустую строку

        :param value: название маршрута
        :raises ValueError: если маршрут не строка или строка пустая
        """
        if type(value) is not str or not value.strip():
            raise ValueError('Маршрут не должен быть пустой строкой')
        self._route = value.strip()

    def __str__(self):
        """
        Возвращает строку с характеристиками автобуса

        :return: строка с описанием и маршрутом
        """
        base_info = super().__str__()
        return f'{base_info} \nМаршрут: {self.route}'

    @classmethod
    def from_dict(cls, d):
        """
        Создаёт объект Bus из словаря

        :param d: словарь с ключами speed, capacity, route
        :return: новый объект Bus
        """
        return cls(d.get('speed'), d.get('capacity'), d.get('route'))

class Truck(Transport):
    """
    Грузовик — наследник Transport с расчётом стоимости перевозки.

    Атрибуты:
        _speed (float): скорость грузовика.
        _capacity (int): вместимость грузовика.
        _load_capacity (float): грузоподъёмность.
    """

    def __init__(self, speed, capacity, load_capacity):
        """
        Инициализирует объект грузовика

        :param speed: скорость
        :param capacity: вместимость
        :param load_capacity: грузоподъёмность
        """
        super().__init__(speed, capacity)
        self._load_capacity = None
        self.load_capacity = load_capacity

    @property
    def load_capacity(self):
        """
        Возвращает грузоподъёмность грузовика
        """
        return self._load_capacity

    @load_capacity.setter
    def load_capacity(self, value):
        """
        Устанавливает грузоподъёмность с проверкой корректности ввода

        :param value: новое значение грузоподъёмности
        :raises ValueError: если грузоподъёмность не число или меньше/равна нулю
        """
        if type(value) not in (int, float):
            raise ValueError('Грузоподъемность должна быть числом')
        if value <= 0:
            raise ValueError('Грузоподъемность должна быть больше нуля')
        self._load_capacity = float(value)

    def delivery_cost(self, distance):
        """
        Рассчитывает стоимость перевозки груза

        :param distance: расстояние перевозки (км)
        :return: стоимость перевозки
        :raises ValueError: если расстояние меньше или равно нулю
        """
        if distance <= 0:
            raise ValueError('Расстояние должно быть больше нуля')
        return self.load_capacity * distance

    def __str__(self):
        """
        Возвращает строку с характеристиками грузовика

        :return: строка с описанием и грузоподъёмностью
        """
        base_info = super().__str__()
        return f'{base_info}, грузоподъемность: {self.load_capacity}т'

    @classmethod
    def from_dict(cls, d):
        """
        Создаёт объект Truck из словаря

        :param d: словарь с ключами speed, capacity, load_capacity
        :return: новый объект Truck
        """
        return cls(d.get('speed'), d.get('capacity'), d.get('load_capacity'))


class Taxi(Transport):
    """
    Такси — наследник Transport с расчётом стоимости поездки по тарифу.

    Атрибуты:
        _speed (float): скорость такси.
        _capacity (int): вместимость такси.
        _tariff (float): тариф за километр пути.
    """

    def __init__(self, speed, capacity, tariff):
        """
        Инициализирует объект такси

        :param speed: скорость
        :param capacity: вместимость
        :param tariff: тариф за километр пути
        """
        super().__init__(speed, capacity)
        self._tariff = None
        self.tariff = tariff

    @property
    def tariff(self):
        """
        Возвращает текущий тариф такси
        """
        return self._tariff

    @tariff.setter
    def tariff(self, value):
        """
        Устанавливает тариф с проверкой на положительное число

        :param value: новое значение тарифа
        :raises ValueError: если тариф не число или меньше/равен нулю
        """
        if type(value) not in (int, float):
            raise ValueError('Тариф должен быть числом')
        if value <= 0:
            raise ValueError('Тариф должен быть больше нуля')
        self._tariff = float(value)

    def trip_cost(self, distance):
        """
        Рассчитывает стоимость поездки на заданное расстояние

        :param distance: расстояние поездки
        :return: стоимость поездки
        :raises ValueError: если расстояние меньше или равно нулю
        """
        if distance <= 0:
            raise ValueError('Расстояние должно быть больше нуля')
        return self.tariff * distance

    def __str__(self):
        """
        Возвращает строку с характеристиками такси

        :return: строка с описанием и тарифом
        """
        base_info = super().__str__()
        return f'{base_info}, тариф: {self.tariff} руб/км'

    @classmethod
    def from_dict(cls, d):
        """
        Создаёт объект Taxi из словаря

        :param d: словарь с ключами speed, capacity, tariff
        :return: новый объект Taxi
        """
        return cls(d.get('speed'), d.get('capacity'), d.get('tariff'))


if __name__ == '__main__':
    print('Создание объектов')
    bus = Bus(65, 40, 'Москва - Лондон')
    truck = Truck(80, 2, 12.5)
    print(bus)
    print(truck)
    print(f'Стоимость перевозки: {truck.delivery_cost(100)} руб.\n')

    print('Создание объектов через классовый метод')
    taxi_data = {'speed': 95, 'capacity': 4, 'tariff': 25.0}
    taxi = Taxi.from_dict(taxi_data)
    generic_transport = Transport.from_dict({'speed': 50, 'capacity': 5})
    print(taxi)
    print(generic_transport)
    print(f'Стоимость поездки (12 км): {taxi.trip_cost(1200)} руб.\n')

    print('Попытка задать недопустимую скорость')
    try:
        transport_2 = Transport(speed=-10.0, capacity=5)
    except ValueError as error:
        print(error)

    print('Полиморфный вызов метода')
    fleet = [bus, truck, taxi, generic_transport]
    speed_limit = 70

    for vehicle in fleet:
        over_limit = 'Да' if vehicle.over_speedlimit(speed_limit) else 'Нет'
        print(f'{vehicle} | Превышение {speed_limit} км/ч {over_limit}')