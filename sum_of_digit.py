num=int(input("Enter a number:"))
total = 0
while num>0:
 total=total+num%10
 num=num//10
print("sum of the digits of the number is :" ,total)
