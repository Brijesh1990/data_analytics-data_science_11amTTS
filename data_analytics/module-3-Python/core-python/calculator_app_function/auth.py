# multiple login with users via email | password 
def dev(email,pwd):
    email=input("Enter your email :")
    pwd=input("Enter your password :")
    if email=='developer@gmail.com' and pwd=='dev123':
        print("You are Logged in as Developer Successfully")
    else:
        print("Your email and password are Incorrect please try again")
            

def manager(email,pwd):
    email=input("Enter your email :")
    pwd=input("Enter your password :")
    if email=='manager@gmail.com' and pwd=='man123':
        print("You are Logged in as Manager Successfully")
    else:
        print("Your email and password are Incorrect please try again")
        
    