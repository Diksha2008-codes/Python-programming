nums=input("Enter the numbers:").split()
count={}
for num in nums:
    if num in count:
        count[num]=count[num]+1
    else:
     count[num]=1
for num in count:
   print(num,":",count[num])
   most=""
   highest=0
   for nums in count:
      if count[nums]>highest:
         highest=count[nums]
         most=highest
print("Most frequent:",most,"(",highest,"times)")