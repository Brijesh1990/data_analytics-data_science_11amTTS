# encapsulation is an features of oops 
# encapsulation is wrap up a data in single object i.e called encapsulation
# data access in encapsulation by access modifier 
# access modifier are access data in form of Private | public | protected 

# examples :  

# public   :access data anywhere of class 
# private  :access only inside of class
# protected:only access by one child class  

# class employee:
#     def __init__(self,name):
#         # public attributes
#         self.name=name 
#     # public method 
#     def show_age(self,age):
#         print(age)
#     # public method 
#     def show_address(self,address):
#         print(address)

# # create an object
# obj=employee("brijesh")
# print(obj.name)  ##accessible 
# obj.show_age(35) ##accessible 
# obj.show_address("150 feet ring road rajkot") # accessible 

# class employee:
#     def __init__(self,name):
#         # public attributes
#         self.name=name 
#     # public method 
#     def show_age(self,age):
#         print(age)
#     # private method 
#     def show_address(self):
#         print("Address is :",self.__address)

# # create an object
# obj=employee("brijesh")
# print(obj.name)  ##accessible 
# obj.show_age(35) ##accessible 
# obj.show_address("150 feet ring road rajkot") # Not accessible because we set address is private 
 
 
 
# accessible via protected 
class employee:
    def __init__(self,name,age):
        self.name=name
        self.age=age 
# call protected method 
class subemployee(employee):
    def show_age(self):
        print("Employee Name is :",self.name)
        print("Employee Age is :",self.age)
# create an object 
obj=subemployee("brijesh kumar pandey",35)
obj.show_age()
# accessible name and age due to using protected method 
