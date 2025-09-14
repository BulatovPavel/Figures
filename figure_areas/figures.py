from abc import ABC, abstractmethod
from math import pi
from typing import Union

# Абстрактный класс фигуры
class Figure(ABC):
    # Абстрактный метод для вычисления площади. Реализуется для каждой фигуры отдельно и обеспечивает полиморфизм
    @abstractmethod
    def area(self):
        pass

# Класс круга
class Circle(Figure):
    # Метод для инициализации
    def __init__(self, radius: Union[int, float])->Union[int, float]:
        if radius <= 0:
            raise ValueError('Radius must be positive')

        self.radius = radius
    
    def area(self):
        return pi*self.radius**2
    
# Класс треугольника
class Triangle(Figure):
    def __init__(self, ab, bc, ac):
        # Порядок сторон в случае треугольника не важен, так как при перестановке сторон получится 
        # Треугольник, равный исходному
        if ab <= 0 or bc <= 0 or ac <= 0:
            raise ValueError('All arguments must be positive')
        
        if (ab + bc <= ac or
            bc + ac <= ab or
            ab + ac <= bc):
            raise ValueError('Sum of 2 any sides must be greater then the 3rd one')

        self.ab = ab
        self.bc = bc
        self.ac = ac
    
    def area(self):
        # Воспользуемся формулой Герона
        p = (self.ab + self.bc + self.ac) / 2
        return (p*(p - self.ab)*(p - self.bc)*(p-self.ac))**0.5
    
    # Проверка, является ли треугольник прямоугольным
    def is_rect(self):
        # По теореме Пифагора
        return (self.ab**2 == self.bc**2 + self.ac**2 or
                self.bc**2 == self.ac**2 + self.ac**2 or
                self.ac**2 == self.ab**2 + self.bc**2
                )

