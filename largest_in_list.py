numbers=[2,3,5,4,6]
largest = numbers[0]
for num in numbers:
    if largest<num:
        largest=num
print("The largest number of the list is", largest)