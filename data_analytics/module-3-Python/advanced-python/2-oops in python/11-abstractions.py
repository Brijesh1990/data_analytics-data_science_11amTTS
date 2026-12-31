# abstraction is used to Hide some data from some users 
# abstraction is hide internal data from some users can visible only external data
# when we create an class as abstract class we never create an object of abstract class 
# abstract class property access via inheritance 

# examples 

from abc import ABC, abstractclassmethod
class Greet:
    @abstractclassmethod
    def say_hello():
        return 'My name is : Brijesh'

# create an object 
# obj=Greet() #we can't create an object of abstract 
# print(obj.say_hello())

# we can access abstract using inheritance 
class English(Greet):
    def say_hello(self):
        return 'Hello i am Rajesh'
# create object 
obj=English()
print(obj.say_hello())
    
