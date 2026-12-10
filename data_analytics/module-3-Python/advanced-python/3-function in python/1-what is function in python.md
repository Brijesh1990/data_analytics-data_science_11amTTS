# what is function in python ?

1. A function is a block of code that can be performed any specific task i.e called function

2. A function is a block of code that is executed when it is called.

3. A function is a block of code that can take input, perform some operations, and return an output.

4. A function is a block of code that can be reused multiple times in a program.

5. A function is a block of code that can be defined once and used multiple times in a program, which helps in reducing code redundancy and improving code organization.

6. A function returns a single value or multiple values based on the requirement.

7. A function can be defined using the `def` keyword followed by the function name and parentheses. The code block within every function starts with a colon (:) and is indented.

 **syntax of a function in Python:**
```python
def function_name():
    # code block
    return value
call a function using function_name()
```

# types of function 

1. user defined function
2. pre defined function 

# pass parameter or arguments in function
```
def display(fnm):
    return fnm
print(display("rishikesh"))

```

# how to call a function ? 
1. call by values 
2. call by reference 
# how to access function scope ?
1. access as local variable
2. access as global variables

# how to iterate function ? 

```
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
    
```