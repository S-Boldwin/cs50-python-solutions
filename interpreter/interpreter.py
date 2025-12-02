name = input("Expression : ")
x,y,z = name.split(' ',2)
x = float(x)
z = float(z)
if y=='+':
    print(x+z)
elif y=='-':
    print(x-z)
elif y=='*':
    print(x*z)
elif y=='/':
    print(x/z)
elif y=='%':
    print(x%z)
else:
    print("Invalid")
