# access function scope 
# there are two way to access function body scope 

# 1. local variable ? 
# 2. global variable ?

# local scope of variable ? 
# local is access only variables data inside of body of function i.e called local variables access

# local variables
# def display():
#     fnm="my firstname is : Brijesh"
#     print(fnm)
# display() 


# global scope of variable ? 
# global is access  variables data inside of body of function and outside of body of function meanse anywhere of function i.e called global variables access

# global variables 
fnm="my firstname is :Rishikesh"
def display():
    global fnm
    print(fnm)
display()