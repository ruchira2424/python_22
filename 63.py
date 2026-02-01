class arithmetic:
    
    def __init__(self,value1,value2):
        self.value1=0
        self.value2=0


    def accept(self):
        self.value1=int(input("enter first value"))
        self.value2=int(input("enter the second number "))

    def addition(self):
        return self.value1+self.value2
    
    def subtraction(self):
        return self.value1-self.value2
    
    def multiplication(self):
        return self.value1*self.value2
    
    def division(self):
        if self.value2==0:
            return "division by zero not allowed "
        else:
            return self.value1/self.value2

obj1=arithmetic(0,0)
obj2=arithmetic(0,0)

obj1.accept()
print("addition" ,obj1.addition())
print("substraction" ,obj1.subtraction())
print("multiplication " ,obj1.multiplication())
print("division ", obj1.division())

obj2.accept()
print("addition" ,obj2.addition())
print("substraction" ,obj2.subtraction())
print("multiplication " ,obj2.multiplication())
print("division ", obj2.division())
        