# logic import here
import auth
# performed Multiple Login Auth on case based 
print("===========================")
print("Multiple Login Auth choice based app")
print("===========================")
print("1. For Logged in as Developer")
print("2. For Logged in as Manager")
print("3. For Logged in as Admin")
print("4. For Logged in as Tutor")
print("5. For Logged in as Students")
print("6. Exit")

while True:
     choice=int(input("Enter your choice : "))
     if choice==1:
        print(auth.dev("email","pwd"))
     elif choice==2:
            print(auth.manager("email","pwd"))
     elif choice==6:
                print("Thanks for using our app Best of Luck")
                break
        