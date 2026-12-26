# what is list in python ? 
#  1. A List is an data types of python 
#  2. A List is stored data inside of [] 
#  3. A List is mutable can  be add | append | update | removed data from list
#  4. A List is stored data is in ordered formate data stored
#  5. A List is can be stored duplicate data
#  6. A List is defined as its constructor same name of class list([]) 
#  7. A List will stored any type of data string , bool, numbers  etc 

# defined List

# data=["jay",24,"IT","150 feet ring road rajkot"]
# print(data)
# print(type(data))
# print(data[0])
# print(data[1])
# print(data[2])
# print(data[3])

# list defined as constructor 

# data=list(["jay",24,"IT","150 feet ring road rajkot"])
# print(data)
# print(type(data))
# print(data[0])
# print(data[1])
# print(data[2])
# print(data[3])


# iterate a id 
# for i in data:
#     print(i)

# for i in data:
#     # print(i[0])
#     print(i)

# slicing method 

# data=list(["jay",24,"IT","150 feet ring road rajkot"])
# print(data[1:0])
# print(data[0:-1])
# print(data[0:-2])
# print(data[::-1])

# list is mutable can be changed add | delete | update data 
data=["jay",24,"IT","150 feet ring road rajkot"]
# add element at end
# data.append("rajkot")
# print(data)

# insert new items in any index
# data.insert(0,"rajesh")
# print(data)

# remove any items 

# data.remove("jay")
# print(data)

# updata data inside of list
# res=data[0]="vijay"
# print(res)
# print(data)

# pop element from list 
res=data.pop()
print(res)
print(data)




