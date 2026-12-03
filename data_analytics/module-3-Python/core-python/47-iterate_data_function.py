# employee data function iterate 
def display():
    employee={
        "id":1001,
        "name":"astha",
        "age":26,
        "departments":"IT",
        "skills":["DA","DS","Python","SQL","Database","Machine learning","AI","Agentic AI","Generative AI"]
        
    }
    print("===========print information=============")
    print(employee)
    print("===========print data types=============")
    print(type(employee))
    print("===========iterate dictionary=============")
    for emp in employee:
        print(emp)
    print("===========iterate dictionary and print its values=============")
    for emp in employee.values():
        print(emp)
    print("===========iterate dictionary and print its values and check its data types=============")
    for emp in employee.values():
            print(emp)
            print(type(emp))
        
display()
    