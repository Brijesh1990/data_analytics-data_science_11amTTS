# atm withdrwal systems app
balance=15000
pin=123456
# create a function for check balanace
def chk_balance():
    print("Your bank balance is :",balance)
# create a function for check balanace
def with_balance():
    global balance
    amount=int(input("Enter your withdrwal amount here :"))
    if amount > balance:
        print("Insufficient amount for withdrwal try again !!!!!")
    elif amount <100:
        print("Ca'Nt withdrwal 50 rupees amount will be list in multiplication of 100,200,500")
    elif balance-amount<500:
        print("Can't withdrwal this amount Minimum 500 is required in Account")
    else:
           # balance=balance - amount
           balance-=amount 
           print("Your Amount Are successfully withdrwal :",balance)
    
    
def chng_pin():
    with open("pin_generated","w") as f:
        newpin=int(input("Enter New pin for change :"))
        if newpin==pin:
            txt=f.write(newpin)
            print("New pin successfully changed",txt)
        else:
            print("something went wrong while chnage pin")    
    
            
def deposit_balance():
        global balance
        amount=int(input("Enter your Deposit amount here :"))
        if amount >90000:
            print("Can not deposited limit more than 90K")
        else:
            # balance=balance + amount
            balance+=amount 
            print("Your Amount Are successfully Deposited :",balance)
            
            
