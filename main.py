class Triangle:
    def __init__(self,name,equation):
        self.name=name
        self.equation=equation
    def info(self):
        print(f"The equation to find the area of {self.name} is {self.equation},Let use try an Example")
    def make_eg(self):
        print("b=4cm , h=2cm , area=4 sqcm")
class Square:
    def __init__(self,name,equation):
        self.name=name
        self.equation=equation
    def info(self):
        print(f"The equation to find the area of {self.name} is {self.equation},Let use try an Example")
    def make_eg(self):
        print("a=4cm , area=16 sqcm")
class Rectangle:
    def __init__(self,name,equation):
        self.name=name
        self.equation=equation
    def info(self):
        print(f"The equation to find the area of {self.name} is {self.equation},Let use try an Example")
    def make_eg(self):
        print("l=4cm , b=2 , area=8 sqcm")
class Paralellogram:
    def __init__(self,name,equation):
        self.name=name
        self.equation=equation
    def info(self):
        print(f"The equation to find the area of {self.name} is {self.equation},Let use try an Example")
    def make_eg(self):
        print("b=4cm , h=2cm , area=16 sqcm")

Triangle1= Triangle("TRIANGLE","1/2BH")
Triangle1.info()
Triangle1.make_eg()
Square1= Square("SQUARE","2a")
Square1.info()
Square1.make_eg()
Rectangle1= Rectangle("RECTANGLE","l*b")
Rectangle1.info()
Rectangle1.make_eg()
Paralellogram1= Paralellogram("PARALELLOGRAM","l*b")
Paralellogram1.info()
Paralellogram1.make_eg()