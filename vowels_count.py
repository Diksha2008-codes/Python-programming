n1=input("Enter the name:")
count=0
for ch in n1:
  if ch in "aeiouAEIOU":
    count=count+1
print("Vowels:",count)