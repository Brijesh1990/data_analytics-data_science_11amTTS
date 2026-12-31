# Multiple inheritance support in python and c++ language only
# Multiple inheritance access or inherit Multiple parent class properties by its single child class i.e called multiple inheritance

#  A  , B , C, D  => E

# examples 

class A:
    def __init__(self,name):
        self.name=name 
    
class B:
    def __init__(self,age):
        self.age=age
class C:
    def __init__(self,salary):
        self.salary=salary 
    
class D:
    def __init__(self,dep):
        self.dep=dep
        
# multiple inheritance 
class E(A,B,C,D):
    def __init__(self, name,age,salary,dep):
        A.__init__(self,name)
        B.__init__(self,age)
        C.__init__(self,salary)
        D.__init__(self,dep)
    # access attributes or properties 
    def display(self):
        print(self.name)
        print(self.age)
        print(self.salary)
        print(self.dep)

# create an object
obj=E("brijesh",35,115000,"IT")
obj.display()
    
        