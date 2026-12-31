# A constructor is a same name of class 
# A constructor is called when we create an object of class
# A constructor automatically called when we create an object of class 
# A constructor defined in python using __init__()

class ABC:
    def __init__(self, name, age):
        self.name=name
        self.age=age 

# create an object of class 
obj=ABC("brijesh",35)
print("My name is :",obj.name)
print("My age is :",obj.age) 
