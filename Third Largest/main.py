numbers = [2, 10, 3, 6, 5]

largest = 0
second_largest = 0
third_largest = 0
for number in numbers:
    if(number > largest):
        third_largest = second_largest
        second_largest = largest
        largest = number
    elif(number > second_largest):
        third_largest = second_largest
        second_largest = number
    elif(number > third_largest):
        third_largest = number
    
print("Largest: ", largest)
print("Second largest: ", second_largest)
print("Third largest: ", third_largest)
