# what is dictionary ? 

#  1. A dictionary is an data types of python 
#  2. A dictionary is stored data inside of {key:value} paired
#  3. A dictionary is mutable can  be add | append | update | removed data 
#  4. A dictionary is stored data is in ordered
#  5. A dictionary is can not stored duplicate data
#  6. A dictionary is defined as its constructor same name of class 
#  7. dictionary will stored any type of data 

# defined dictionary 

# data={"id":1001, "name":"brijesh", "age":35, "department":"IT", "hobby":["playing","reading","singing"]}
# print(data)
# print(type(data))
# print(data["hobby"])
# print(data["id"])
# print(data["name"])
# print(data["age"])

# iterate a id 
# for i in data:
#     print(i)

# for i in data:
#     # print(i[0])
#     print(i)

# print values of dict
# for i in data.values():
#     print(i)


# defined dict as constructor 
emp=dict({
    "id":1, "name":"priyanshu","age":21,"Department":"IT"
})
print(emp)
print(type(emp))
# iterate
# for i in emp:
#     print(i)
# for i in emp.values():
#     print(i)

for i in emp.items():
    print(i)
