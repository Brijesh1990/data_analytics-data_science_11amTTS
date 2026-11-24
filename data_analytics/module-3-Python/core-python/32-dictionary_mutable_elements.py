# defined dictionary
# employee={
#     "name":["sagar","smith","rishi"],
#     "age":[25,23,22]
# }
# print(employee)
# print(type(employee))
# print(employee["name"])
# print(employee["age"])

# dictionary as constructor 
# dictionary defined by its name

# employee=dict({
#     "name":["sagar","smith","rishi"],
#     "age":[25,23,22]
# })

# print(employee)
# print(type(employee))

 
# employee={
#     "name":["sagar","smith","rishi"],
#     "age":[25,23,22]
# }
# print(employee)
# print(type(employee))
# print(employee["name"])
# print(employee["age"])

# mutable : can be changed values of elements 
# employee["name"]="jayraj"
# print(employee)


# removed the data 
# employee["name"].remove("sagar")
# print(employee)

# employee["age"].remove(25)
# print(employee)

# employee["name"].remove("sagar")
# print(employee)


employee={
    id:1,
    "name":"brijesh",
    "age":35
    }

# print(employee)
# print(type(employee))

# res=employee.pop("name")
# print(res)
# print(employee)

# update data in dictionary 
# employee.update({"name":"smith"})
# print(employee)

# clear the dictionary 

# employee.clear()
# print(employee)

# iterations of dictionary
# for i in employee:
#     print(i)
#     print(type(i))


# for i in employee.values():
#     print(i)
#     print(type(i))

# for i in employee.keys():
#     print(i)
#     print(type(i))

for i in employee.items():
    print(i)
    print(type(i))
