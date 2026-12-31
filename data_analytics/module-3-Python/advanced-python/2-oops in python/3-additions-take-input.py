class Addition:
    def __init__(self,a,b):
        self.a=a 
        self.b=b 
        self.c=a+b

# create a input variables 
a=int(input("Enter a values :"))
b=int(input("Enter b values :")) 
obj=Addition(a,b)
print("Additions of numbers is :",obj.c)