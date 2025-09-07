from abc import ABC, abstractmethod

# -----------------------------
# Vehicle Hierarchy
# -----------------------------
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        print(f"{self.name} is moving...")

class Car(Vehicle):
    def move(self):
        print(f"{self.name} is driving on the road.")

class Bike(Vehicle):
    def move(self):
        print(f"{self.name} is riding on two wheels.")

# Example usage
v = Vehicle("Generic Vehicle")
v.move()
Car("Toyota").move()
Bike("Mountain Bike").move()


# -----------------------------
# Shapes and Polymorphism
# -----------------------------
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius * self.radius

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

def total_area(shapes):
    return sum(shape.area() for shape in shapes)

# Example usage
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
print("Total area:", total_area(shapes))


# -----------------------------
# Inheritance with super()
# -----------------------------
class Shape:
    def __init__(self):
        print("Shape __init__ called")

    def calculate_area(self):
        raise NotImplementedError("Subclass must implement this method")

class RectangleShape(Shape):
    def __init__(self, width, height):
        super().__init__()
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

# Example usage
rect = RectangleShape(4, 5)
print("Rectangle area:", rect.calculate_area())


# -----------------------------
# Polymorphism Example
# -----------------------------
class Dog:
    def make_sound(self):
        print("Woof!")

class Cat:
    def make_sound(self):
        print("Meow!")

def process_sound(animal):
    animal.make_sound()

# Example usage
process_sound(Dog())
process_sound(Cat())


# -----------------------------
# Abstract Classes (FileHandler)
# -----------------------------
class FileHandler(ABC):
    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, data):
        pass

class TextFileHandler(FileHandler):
    def __init__(self, filepath):
        self.filepath = filepath

    def read(self):
        with open(self.filepath, 'r', encoding='utf-8') as f:
            return f.read()

    def write(self, data):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            f.write(data)

class BinaryFileHandler(FileHandler):
    def __init__(self, filepath):
        self.filepath = filepath

    def read(self):
        with open(self.filepath, 'rb') as f:
            return f.read()

    def write(self, data):
        with open(self.filepath, 'wb') as f:
            f.write(data)

# Example usage
text_handler = TextFileHandler('notes.txt')
text_handler.write('Hello, ABCs!')
print("Text file content:", text_handler.read())

binary_handler = BinaryFileHandler('image.bin')
binary_handler.write(b'\x89PNG\r\n\x1a\n')
print("Binary file content:", binary_handler.read())
/