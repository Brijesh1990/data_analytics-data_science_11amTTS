# A multilevel inheritance access parent class properties via its  child and also access so on  i.e called multilevel  inheritance

#   A  =>  B => C => D => E 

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

class Plant(Mechanics):
    def __init__(self,model,year,price,mechanicname,address,plantName):
            super().__init__(model,year,price,mechanicname,address)
            self.plantName=plantName
  
   
# create obj
obj=Plant("mercedes Benz sports",1975,85000,"Mr junaid","150 feet ring road rajkot","Near Haji ali mastan Pachchim bangal")
# print(obj)
print("Model is :",obj.model)
print("Manufacturing years is :",obj.year)
print("Car Price is  :",obj.price)
print("Mechanic Name is :",obj.mechanicname)
print("Garage address is :",obj.address)
print("Plant Name or address is :",obj.plantName)
         

