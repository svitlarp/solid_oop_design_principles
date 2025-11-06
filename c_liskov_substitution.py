from abc import ABC, abstractmethod

# Bad example that violates Liscov Substitution Principle
class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    def set_width(self, width):
        self._width = width

    def set_height(self, height):
        self._height = height

    def get_width(self):
        return self._width

    def get_height(self):
        return self._height

    def area(self):
        return self._width * self._height

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, width):
        self._width = width
        self._height = width

    def set_height(self, height):
        self._width = height
        self._height = height


# Best practice
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height
    
    def area(self):
        return self.width * self.height
        
class Circle(Shape):
    def __init__(self, side):
        self.side = side

    def set_side(self, side):
        self.side = side
    
    def area(self):
        return self.side * self.side


rectangle1 = Rectangle(12, 3)
print(rectangle1.area())
circle1 = Circle(5)
print(circle1.area())
