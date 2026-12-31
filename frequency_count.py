nums=input("Enter the numbers:").split()
count={}
for num in nums:
    if num in count:
        count[num]=count[num]+1
    else:
     count[num]=1
for num in count:
   print(num,":",count[num])