# what is  string ? 

#  1. A string is an data types of python 
#  2. A string stored data '' or "" quotation 
#  3. A string is immutable can nt be add | append | update | removed data 
#  4. A string is a set of character stored data inside '' or "" quotation 

# str1='brijesh'
# str2='pandey'
# print("My Name is :"+ str1 + "\n" + "My last name is :"+str2) 


# string can not be accept multiline break EScape

# str="hi i am brijesh i done Mtech(IT)
# i am persuing phd"
# print(str)

# str='''hi i am brijesh i done Mtech(IT)
# i am persuing phd'''
# print(str)

# print('i like buddy's pizza's')

# print("i like buddy's pizza's")

# string formatter 
# string formatter is used to print int | float any values inside of string

# products="samsung galaxy"
# oldprice=18500.56
# price=14500
# qty=1

# print(f"Products name is : {products} \n and Old price is : {oldprice} \n and new price is : {price} \n and Total qty is : {qty}")


# string is immutable can not be changed 
# can not be added | insert | append | delete | update 


# string function 

# len()
# str='rushikesh sharma'
# res=len(str)
# print(res)


# string function list

# str='rushikesh sharma'
# # res=str.capitalize()
# # res=str.casefold()
# res=str.upper()
# res=str.lower()
# res=str.__reversed__()
# res=str.count()
# res=str.center()
# res=str.encode()
# res=str.index()
# res=str.find()
# res=str.format()
# res=str.isalnum()
# res=str.isalpha()
# res=str.isascii()
# res=str.join()
# print(res)


# what is strptime()
# strptime() is used to convert any string formate to date formate

# default print system current timezone date & time 
# import datetime
# # print(datetime.datetime.now())
# date_time="12-12-2026"
# # print(datetime.datetime(date_time))
# res=datetime.datetime.strptime(date_time, "%d-%m-%Y").date()
# print(res)

# from datetime import datetime
# date_time="12-12-2026"
# # print(datetime.datetime(date_time))
# res=datetime.strptime(date_time, "%d-%m-%Y").date()
# print(res)

# from datetime import datetime
# date_time="12-12-2026 11:58:45"
# # print(datetime.datetime(date_time))
# res=datetime.strptime(date_time, "%d-%m-%Y %H:%M:%S")
# print(res)

from datetime import datetime
str="2026-12-20"
print(datetime.strptime(str,"%Y-%m-%d").date())

