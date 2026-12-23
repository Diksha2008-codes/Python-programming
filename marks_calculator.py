marks=[]

for i in range(5):
 m = int(input("Enter the marks:"))
 marks.append(m)
total = sum(marks)
average = total/5
if(average>=90):
    print("Grade is A")
elif(average>=75):
    print("Grade is B")
elif(average>=60):
    print("Grade is C")
else:
    print("Grade is D")
print("total:" , total)
print("average:" ,average)
print("Highest:",max(marks))
print("Lowest:" ,min(marks))
    
