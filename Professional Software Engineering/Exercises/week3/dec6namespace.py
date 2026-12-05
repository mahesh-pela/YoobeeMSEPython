# import math
# pi = 3
# print("Global pi =", pi)

# def myfunc():
#     pi = 4
#     print("Pi in myfunc =", pi)

# myfunc()

# print("Global pi =", pi)
# print("Math pi =", math.pi)


# x = 10
# def blah():
#     x = 20
#     print(x)
  
# blah()

# global variable
x = 10
def blah():
    global x
    print("In blah, x =", x)
    x = 20

print("Initially, x =",x)
blah()
print("Post-blah, x =",x)