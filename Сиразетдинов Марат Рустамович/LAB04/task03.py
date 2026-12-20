from abc import ABC, abstractmethod
import random

ADULT_NUMBER = 18
RETIREMENT_AGE = 65
MONTHS_IN_YEAR = 12
MAX_AGE = 120
ROUND_DIGITS = 2


class Person:
    """
    Базовый класс, описывающий человека.

    Атрибуты:
        _name (str): имя человека.
        _gender (str): пол ('М' или 'Ж').
        _age (int): возраст.
    """

    def __init__(self, name, gender, age):
        """
        Инициализирует объект человека

        :param name: имя человека
        :param gender: пол (М или Ж)
        :param age: возраст
        :raises ValueError: если параметры не прошли валидацию
        """
        self._name = None
        self._gender = None
        self._age = None
        self.name = name
        self.gender = gender
        self.age = age

    @property
    def name(self):
        """
        Возвращает имя человека
        """
        return self._name

    @name.setter
    def name(self, value):
        """
        Устанавливает имя с проверкой на непустую строку

        :param value: новое имя
        :raises ValueError: если имя не строка или пустая строка
        """
        if type(value) is not str or not value.strip():
            raise ValueError('Имя должно быть непустой строкой')
        self._name = value.strip()

    @property
    def gender(self):
        """
        Возвращает пол человека
        """
        return self._gender

    @gender.setter
    def gender(self, value):
        """
        Устанавливает пол с проверкой корректного значения

        :param value: пол (М или Ж)
        :raises ValueError: если пол не указан как 'М' или 'Ж'
        """
        if type(value) is not str or value.strip().upper() not in ('М', 'Ж'):
            raise ValueError("Пол должен быть указан как 'М' или 'Ж'")
        self._gender = value.strip().upper()

    @property
    def age(self):
        """
        Возвращает возраст человека
        """
        return self._age

    @age.setter
    def age(self, value):
        """
        Устанавливает возраст с проверкой диапазона

        :param value: возраст в годах
        :raises ValueError: если возраст не целое число или вне диапазона от 0 до MAX_AGE
        """
        if type(value) is not int:
            raise ValueError('Возраст должен быть целым числом')
        if not (0 <= value <= MAX_AGE):
            raise ValueError(f'Возраст должен быть от 0 до {MAX_AGE} лет')
        self._age = value

    def __str__(self):
        """
        Возвращает строку с основной информацией о человеке

        :return: строка с описанием персоны
        """
        return (
            f'{self.__class__.__name__}: \n'
            f'Имя: {self.name}, пол: {self.gender}, возраст: {self.age} лет'
        )

    def is_adult(self):
        """
        Проверяет, является ли человек совершеннолетним

        :return: True, если возраст >= ADULT_NUMBER
        """
        return self.age >= ADULT_NUMBER

    @classmethod
    def create_person(cls, name, gender, age):
        """
        Классовый метод для создания объекта Person через переменные

        :param name: имя человека
        :param gender: пол ('М' или 'Ж')
        :param age: возраст
        :return: новый объект класса
        """
        return cls(name, gender, age)

class Employee(Person, ABC):
    """
    Абстрактный класс сотрудника — наследник Person.

    Атрибуты:
        _name (str): имя сотрудника.
        _gender (str): пол ('М' или 'Ж').
        _age (int): возраст.
        _position (str): должность.
        _salary (float): ежемесячная зарплата.
        _expenses (float): усреднённые расходы в месяц.
        _is_alive (bool): статус жизнеспособности сотрудника.
    """

    def __init__(self, name, gender, age, position, salary, expenses):
        """
        Инициализирует объект сотрудника

        :param name: имя сотрудника
        :param gender: пол ('М' или 'Ж')
        :param age: возраст
        :param position: должность
        :param salary: ежемесячная зарплата
        :param expenses: усреднённые расходы в месяц
        :raises ValueError: если параметры не прошли валидацию или расходы превышают зарплату
        """
        super().__init__(name, gender, age)
        self._position = None
        self._salary = None
        self._expenses = None
        self._is_alive = True

        self.position = position
        self.salary = salary
        self.expenses = expenses

        if self.expenses > self.salary:
            self._is_alive = False
            raise ValueError(
                f'Сотрудник {self.name} умер: расходы ({self.expenses}) '
                f'превышают зарплату ({self.salary})'
            )

    @property
    def position(self):
        """
        Возвращает должность сотрудника.
        """
        return self._position

    @position.setter
    def position(self, value):
        """
        Устанавливает должность с проверкой.

        :param value: название должности
        :raises ValueError: если должность не строка или пустая строка
        """
        if type(value) is not str or not value.strip():
            raise ValueError('Должность должна быть непустой строкой')
        self._position = value.strip()

    @property
    def salary(self):
        """
        Возвращает зарплату сотрудника
        """
        return self._salary

    @salary.setter
    def salary(self, value):
        """
        Устанавливает зарплату с проверкой на положительное число

        :param value: размер зарплаты
        :raises ValueError: если зарплата не число или меньше/равна нулю
        """
        if type(value) not in (int, float):
            raise ValueError('Зарплата должна быть числом')
        if value <= 0:
            raise ValueError('Зарплата должна быть больше нуля')
        self._salary = float(value)

    @property
    def expenses(self):
        """
        Возвращает ежемесячные расходы сотрудника.
        """
        return self._expenses

    @expenses.setter
    def expenses(self, value):
        """
        Устанавливает расходы с проверкой на неотрицательное число

        :param value: сумма расходов в месяц
        :raises ValueError: если расходы не число или меньше нуля
        """
        if type(value) not in (int, float):
            raise ValueError('Расходы должны быть числом')
        if value < 0:
            raise ValueError('Расходы не могут быть отрицательными')
        self._expenses = float(value)

    @abstractmethod
    def work(self):
        """
        Абстрактный метод, описывающий рабочий процесс сотрудника
        """
        pass

    def calculate_cashflow(self, months):
        """
        Рассчитывает чистый приток денег за N месяцев

        :param months: количество месяцев
        :return: накопленная сумма за указанный период
        :raises ValueError: если количество месяцев не целое число > 0
        """
        if type(months) is not int or months <= 0:
            raise ValueError('Количество месяцев должно быть целым числом > 0')
        monthly_profit = self.salary - self.expenses
        return round(monthly_profit * months, ROUND_DIGITS)

    def calculate_pension_savings(self):
        """
        Рассчитывает сумму, которую сотрудник скопит до пенсии

        :return: итоговые накопления до пенсии
        """
        if self.age >= RETIREMENT_AGE:
            return 0.0
        months_left = (RETIREMENT_AGE - self.age) * MONTHS_IN_YEAR
        return self.calculate_cashflow(months_left)

    def __str__(self):
        """
        Возвращает строку с информацией о сотруднике

        :return: строка с описанием сотрудника
        """
        base_info = super().__str__()
        return (
            f'{base_info}\n'
            f'Должность: {self.position}, зарплата: {self.salary} руб., '
            f'расходы: {self.expenses} руб.'
        )

class Manager(Employee):
    """
    Класс менеджера — наследник Employee.

    Атрибуты:
        _subordinates (list[Employee]): список подчинённых сотрудников.
    """

    def __init__(self, name, gender, age, salary, expenses, subordinates=None):
        """
        Инициализирует объект менеджера

        :param name: имя менеджера
        :param gender: пол
        :param age: возраст
        :param salary: зарплата
        :param expenses: расходы в месяц
        :param subordinates: начальный список подчинённых
        :raises ValueError: если переданы некорректные подчинённые или параметры
        """
        super().__init__(name, gender, age, 'Менеджер', salary, expenses)
        self._subordinates = []
        if subordinates:
            for person in subordinates:
                self.add_subordinate(person)

    @property
    def subordinates(self):
        """
        Возвращает копию списка подчинённых
        """
        return self._subordinates.copy()

    def add_subordinate(self, employee):
        """
        Добавляет сотрудника в список подчинённых

        :param employee: объект сотрудника
        :raises ValueError: если переданный объект не является наследником Employee
        """
        if not issubclass(type(employee), Employee):
            raise ValueError('Подчинённый должен быть объектом Employee')
        if employee not in self._subordinates:
            self._subordinates.append(employee)

    def remove_subordinate(self, employee):
        """
        Удаляет сотрудника из списка подчинённых

        :param employee: объект сотрудника для удаления
        """
        if employee in self._subordinates:
            self._subordinates.remove(employee)

    def hold_meeting(self):
        """
        Проводит митинг для текущих подчинённых

        :return: строка с отчётом о проведении митинга
        """
        if not self._subordinates:
            return f'Менеджер {self.name} проводит митинг в одиночестве.'
        names = ', '.join(emp.name for emp in self._subordinates)
        return f'Менеджер {self.name} проводит митинг для: {names}'

    def work(self):
        """
        Реализация рабочего процесса менеджера

        :return: описание работы менеджера
        """
        return f'{self.name} управляет командой из {len(self._subordinates)} чел. и ставит задачи'

    def __str__(self):
        """
        Возвращает полную информацию о менеджере

        :return: строка с описанием менеджера
        """
        base_info = super().__str__()
        return f'{base_info} \nПодчинённых: {len(self._subordinates)} чел'


class Developer(Employee):
    """
    Класс разработчика — наследник Employee.

    Атрибуты:
        _languages (list[str]): список языков программирования.
    """

    def __init__(self, name, gender, age, salary, expenses, languages):
        """
        Инициализирует объект разработчика

        :param name: имя разработчика
        :param gender: пол ('М' или 'Ж')
        :param age: возраст
        :param salary: зарплата
        :param expenses: расходы в месяц
        :param languages: список языков программирования
        :raises ValueError: если список языков пустой или передан не списком/кортежем
        """
        super().__init__(name, gender, age, 'Разработчик', salary, expenses)
        self._languages = []
        if type(languages) not in (list, tuple) or not languages:
            raise ValueError('Нужно передать непустой список языков')
        self._languages = [str(lang).strip() for lang in languages]

    @property
    def languages(self):
        """
        Возвращает копию списка языков программирования
        """
        return self._languages.copy()

    def write_code(self):
        """
        Пишет код на случайном языке из списка навыков разработчика

        :return: строка с результатом работы
        """
        chosen_lang = random.choice(self._languages)
        return f'Разработчик {self.name} пишет код на языке {chosen_lang}.'

    def work(self):
        """
        Реализация рабочего процесса разработчика

        :return: описание работы разработчика
        """
        return self.write_code()

    def __str__(self):
        """
        Возвращает полную информацию о разработчике

        :return: строка с описанием разработчика
        """
        base_info = super().__str__()
        langs = ', '.join(self._languages)
        return f'{base_info} \nЯзыки программирования: {langs}'


class Designer(Employee):
    """
    Класс дизайнера — наследник Employee.

    Атрибуты:
        _tools (list[str]): список инструментов дизайна.
    """

    def __init__(self, name, gender, age, salary, expenses, tools):
        """
        Инициализирует объект дизайнера

        :param name: имя дизайнера
        :param gender: пол
        :param age: возраст
        :param salary: зарплата
        :param expenses: расходы в месяц
        :param tools: список инструментов дизайна
        :raises ValueError: если список инструментов пустой или передан не списком/кортежем
        """
        super().__init__(name, gender, age, 'Дизайнер', salary, expenses)
        self._tools = []
        if type(tools) not in (list, tuple) or not tools:
            raise ValueError('Нужно передать непустой список инструментов')
        self._tools = [str(tool).strip() for tool in tools]

    @property
    def tools(self):
        """
        Возвращает копию списка инструментов дизайнера
        """
        return self._tools.copy()

    def create_mockup(self, project_name='нового сайта'):
        """
        Создаёт макет с использованием инструментов дизайнера

        :param project_name: название проекта для макета
        :return: строка с описанием созданного макета
        """
        tool = random.choice(self._tools)
        return f'Дизайнер {self.name} создаёт макет {project_name} в программе {tool}.'

    def work(self):
        """
        Реализация рабочего процесса дизайнера

        :return: описание работы дизайнера
        """
        return self.create_mockup()

    def __str__(self):
        """
        Возвращает полную информацию о дизайнере

        :return: строка с описанием дизайнера
        """
        base_info = super().__str__()
        tools_str = ', '.join(self._tools)
        return f'{base_info} \nИнструменты: {tools_str}'


if __name__ == '__main__':
    print('\nПроверка:')
    person = Person.create_person('Алексей', 'М', 17)
    print(person)
    print(f'Совершеннолетний: {"Да" if person.is_adult() else "Нет"}')

    print('\nСоздание сотрудников и проверка финансовых методов:')
    dev = Developer('Илья', 'М', 28, 180000, 70000, ['Python', 'Java', 'C++'])
    designer = Designer('Екатерина', 'Ж', 25, 130000, 55000, ['Figma', 'Adobe'])
    manager = Manager('Ольга', 'Ж', 34, 210000, 90000, [dev])

    manager.add_subordinate(designer)
    print(manager.hold_meeting())
    print(
        f'Приток {dev.name} за 6 мес.: {dev.calculate_cashflow(6)} руб.'
    )
    print(
        f'Накопления {dev.name} до пенсии: {dev.calculate_pension_savings()} руб.'
    )

    print('\nПолиморфный вызов методов work и __str__:')
    staff = (manager, dev, designer)
    for employee in staff:
        print(employee)
        print(f'Работа: {employee.work()}\n')