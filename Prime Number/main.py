import math

def isPrime(num):
    if num <= 1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

numbers = [1,2,3,4,5,6,7,8,9,10]
for number in numbers:
    if isPrime(number):
        print(number)
