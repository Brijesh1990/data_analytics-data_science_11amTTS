# method overriding is types of oops polymorphism
# method overriding is performed any operation or task using same function pass with same  arguments i.e called method overriding

# examples

class display1:
    def info(self,a,b):
        print(a)
        print(b)
class display2(display1):
    def info(self,a,b,c,d):
        print(a)
        print(b)
        print(c)
        print(d)
        # performed operations
        # a+=b
        a*=b
        # print("Multiplication of Numbers is :",a)
        print("Additions of  Numbers is :",a)
# create object
obj=display2()
obj.info(10,20,30,40)