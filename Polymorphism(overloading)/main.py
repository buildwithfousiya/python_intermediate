def random(a, b = None, c = 0):
    if b:
        return a * b
    if c:
        return a / c
    return a * 2
print(random(10))
print(random(2, 3))
print(random(a = 10,c = 2))

    