# A single inheritance access parent class properties via its one child class i.e called single inheritance

#   A  =>  B

# examples 

class Car:
    def __init__(self,model,year,price):
        self.model=model
        self.year=year
        self.price=price 
class Mechanics(Car):
    def __init__(self,model,year,price,mechanicname,address):
        super().__init__(model,year,price)
        self.mechanicname=mechanicname
        self.address=address 
# create obj
obj=Mechanics("mercedes Benz sports",1975,85000,"Mr junaid","150 feet ring road rajkot")
# print(obj)
print("Model is :",obj.model)
print("Manufacturing years is :",obj.year)
print("Car Price is  :",obj.price)
print("Mechanic Name is :",obj.mechanicname)
print("Garage address is :",obj.address)
         

