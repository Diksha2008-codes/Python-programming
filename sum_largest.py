num=[]
for i in range(5):
    n=int(input("Enter the list element:"))
    num.append(n)
total=0
largest=num[0]
for n in num:
 total=total+n
 if(largest<n):
    largest=n
print("The largest element of the list is",largest)
print("The sum of the element of the list is",total)