# logic import here
import logic
# performed all calculation on case based 
print("===========================")
print("Calculator choice based app")
print("===========================")
print("1. For Additions")
print("2. For Substractions")
print("3. For Multiplications")
print("4. For Divisions")
print("5. For Modulas")
print("6. Exit")

while True:
    choice=int(input("Enter your choice : "))
    if choice==1:
        print("Additions of numbers is :",logic.add("a","b"))
    elif choice==2:
        print("Substractions of numbers is :",logic.subs("a","b"))
    elif choice==3:
        print("Multiplication of numbers is :",logic.mult("a","b"))
    elif choice==4:
            print("Divisions of numbers is :",logic.div("a","b"))
    elif choice==5:
            print("Modulas of numbers is :",logic.mod("a","b"))
    elif choice==6:
            print("Thanks for used our app")
            break