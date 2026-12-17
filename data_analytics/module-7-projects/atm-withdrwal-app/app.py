# reused module 
import logic 
pin=123456
entered_pin=int(input("Enter your bank pin :"))
# check pin same as entered pin
if entered_pin==pin:
    while True:
        print("====================================================================")
        print("================ATM withdrwal system App=============================")
        print("====================================================================")
        # entered choice
        print("1: Check Balance")
        print("2: Withdrwal Money")
        print("3: Change Pin")
        print("4: Deposit Money")
        print("5: Exit")
        choice=int(input("Enter your choice :"))
        # check conditions 
        if choice==1:
            print(logic.chk_balance())
        elif choice==2:
            print(logic.with_balance())
        elif choice==3:
            print(logic.chng_pin())
        elif choice==4:
            print(logic.deposit_balance())
        elif choice==5:
            print("Thanks for using our services")
            break
else:
    print("You are entered wrong pin try again")
                   