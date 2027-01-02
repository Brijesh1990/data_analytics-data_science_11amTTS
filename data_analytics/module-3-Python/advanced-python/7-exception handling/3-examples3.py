# check exception 
try:
    n=0
    res=100/n 
except ZeroDivisionError:
    print('You can not divide by zero')
else:
    print('The result is :',res)

finally:
    print('Execution is completed')
