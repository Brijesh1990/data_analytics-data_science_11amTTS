# what is set in python ? 
#  1. A set is an data types of python 
#  2. A set is stored data inside of {} bracket with key:value paired 
#  3. A set is mutable can  be add | append | update | removed data from set
#  4. A set is stored data is in unordered formate data stored
#  5. A set is can not be stored duplicate data its removed duplicate or replaced duplicate data
#  6. A set is defined as its constructor same name of class set({}) 
#  7. A set will stored any type of data string , bool, numbers  etc 
#  8. set does not support sliced method

# defined set

# data={"jay",24,"IT","150 feet ring road rajkot"}

# print(data)
# print(type(data))

# set defined as constructor 

# data=set({"jay",24,"IT","150 feet ring road rajkot"})
# print(data)
# print(type(data))


# iterate a id 
# data=set({"jay",24,"IT","150 feet ring road rajkot"})
# for i in data:
#     print(i)


# set is mutable can be changed add | delete | update data 

# data={"jay",24,"IT","150 feet ring road rajkot"}
# add element at end
# data.add("vijay")
# print(data)


# remove any items from set
# data.remove("jay")
# print(data)
# data.pop()
# print(data)

# updata data inside of set
# data={"jay",24,"IT","150 feet ring road rajkot"}
# res=data.update("kumar")
# print(res)
# print(data)

# add for update element used discard
# data.discard("jay")
# data.add("kumar")
# print(data)

# pop element from list 
# res=data.pop()
# print(res)
# print(data)

# can not stored duplicate replaced duplicate values
data={10,20,30,10,30,50,60,40,50}
print(data)


