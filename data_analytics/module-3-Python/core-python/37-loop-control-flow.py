# loop control flow are used to control the flow of loop in python

# break: break statements is used to break the loop when condition is true and it will exit the loop and control will be transferred to next statement after the loop


# continue: continue statements is used to skip the current iteration of the loop and move to the next iteration


# for i in range(1,11):
#     if i==5:
#         break
#     print(i)

for i in range(1,11):
    if i==5 or i==6 or i==9:
        continue
    print(i)
