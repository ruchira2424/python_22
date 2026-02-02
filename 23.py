class numbers:


    def __init__(self,value):
        self.value=value

    def chkprime(self):
        if self.value<2:
            return False
        for i in range (2,int(self.value**0.5)+1):
            if self.value%i==0:
                return False
        return True
    
    def chkperfect(self):
        sum=0
        for i in range(1,self.value):
            if self.value%i==0:
                sum=sum+i
        if sum==self.value:
            return True
        else:
            return False    
        
    def factors(self):
        factor=[]
        for i in range (1,self.value+1):
            if self.value%i==0:
                factor.append(i)
                print(f"Factors of {self.value}: {factor}")
        return factor 
    
    def sumfactors(self):
        return sum(self.factors())
    
num1=numbers(28)
num2=numbers(15)

print(num1.chkprime())     
print(num1.chkperfect())   
num1.factors()             
print(num1.sumfactors())    

print(num2.chkprime())    
print(num2.chkperfect())    
num2.factors()              
print(num2.sumfactors())  