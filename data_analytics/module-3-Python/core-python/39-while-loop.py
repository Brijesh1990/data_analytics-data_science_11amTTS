# number of iteration reapted more than once time there we used loop statements
# while loop is used to repeat a block of code until the condition is true
# declared the variable and then checked the condition and then executed the block of code until the condition is true


# true condition
# i=0
# while i<10:
#     print(i)
#     i+=1 #i=i+1


# i=0
# while i<=10:
#     print(i)
#     i+=1 #i=i+1

# false condition
# i=0
# while i>=10:
#     print(i)
#     i+=1 #i=i+1


# control flow statements are used to control the flow of loop in python

# i=0
# while i<10:
#     if i==5 or i==6 or i==9:
#         i+=1
#         continue
#     print(i)
#     i+=1


# break statements is used to break the loop when condition is true and it will exit the loop and control will be transferred to next statement after the loop

# i=0
# while i<10:
#     if i==5:
#         break
#     print(i)
#     i+=1

i=0
while i<10:
    if i==5:
        i+=1
        continue
    if i==8:
        break
    print(i)
    i+=1