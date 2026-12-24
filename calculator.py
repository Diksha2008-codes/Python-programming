n1=int(input("Enter the first number:"))
n2=int(input("Enter the second number:"))
op=input("Choose operator(+,-,/,*):")
if op== "+":
    print("Sum",n1+n2)
elif op== "-":
    print("Difference",n1-n2)
elif op=="*":
 print("Product",n1*n2)
elif op=="/":
 if n2!=0:
  print("Division",n1/n2)
 else:
  print("Division not possible")
else:
 print("Operator is invalid")