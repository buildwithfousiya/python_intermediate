numbers = [2, 10, 3, 6, 5]

largest = 0
secondLargest = 0
for number in numbers:
    if(number > largest):
        secondLargest = largest
        largest = number
    elif(number > secondLargest):
        secondLargest = number
    
print("Largest: ", largest)
print("Second largest: ", secondLargest)
    