class circle:
    PI= 3.14

    def __init__(self,radius,area,circumference):
        self.radius=0.0
        self.area=0.0
        self.circumference=0.0

    def accept(self):
        self.radius=float(input("enter the radius of circle: "))

    def calculatearea(self):
        self.area=circle.PI*self.radius*self.radius

    def calculatecircumference(self):
        self.circumference=2*circle.PI*self.radius

    def display(self):
        print("radius :",self.radius)
        print("area: ",self.area)
        print("circumference:",self.circumference)

obj1=circle(0,0,0)
obj2=circle(1,1,1)

obj1.accept()
obj1.calculatearea()
obj1.calculatecircumference()       
obj1.display()

obj2.accept()
obj2.calculatearea()
obj2.calculatecircumference()       
obj2.display()