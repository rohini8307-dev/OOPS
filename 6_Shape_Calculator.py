from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius*self.radius
    def perimeter(self):
        return 2*3.14*self.radius

class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2*(self.length+self.width)

class Triangle(Shape):
    def __init__(self,a,b,c,height):
        self.a=a
        self.b=b
        self.c=c
        self.height=height
    def area(self):
        return 0.5*self.b*self.height
    def perimeter(self):
        return self.a+self.b+self.c

circle=Circle(5)
rectangle=Rectangle(10,5)
triangle=Triangle(3,4,5,3)

shapes=[circle,rectangle,triangle]

for shape in shapes:
    print("Area:",shape.area())
    print("Perimeter:",shape.perimeter())
