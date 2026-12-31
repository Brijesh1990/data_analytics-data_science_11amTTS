# A constructor is same name of class 
# A constructor is defined in python via __init__()
# A constructor will called automatically when its class object defined or  created 

class Animal:
    def __init__(self,petname,breed):
        self.petname=petname
        self.breed=breed
# create an object 
obj=Animal("Tiger","bull Dog")
print("My petName is :",obj.petname)
print("My pet Breed is :",obj.breed)
        
