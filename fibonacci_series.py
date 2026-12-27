n=int(input("Enter the number:"))
a=0
b=1
for i in range(1,n):
    c=a+b
    a=b
    b=c
    print("The fibonacci sries is",a)