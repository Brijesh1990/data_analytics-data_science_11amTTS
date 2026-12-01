# loop within another loop is called nested loop
# syntax of nested loop:
# for i in range(n):
#     for j in range(m):
#         # code block

# w.a.p to print a triangle star pattern using nested loop



# first loop is print its row and second loop is print its column
# for i in range(1,6):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()


# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()


# for i in range(1,6):
#     for j in range(1,i+1):
#         print("@",end="")
#     print()


# reverse triangle star pattern using nested loop
for i in range(5,0,-1):
    for j in range(1,i+1):
        print("*",end="")
    print()