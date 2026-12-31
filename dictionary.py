word=input("Enter a word:")
count={}
for ch in word:
 if ch in count:
  count[ch]=count[ch]+1
 else:
  count[ch]=1
for ch in count:
 print(ch,":",count[ch])