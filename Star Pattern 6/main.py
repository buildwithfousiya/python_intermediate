for i in range(1,6):
    k = 1
    for j in range(1,10):
        if(6-i <= j and i+4 >= j and k):
            print("*",end="")
            k = 0
        else:
            print(" ",end="")
            k = 1
    print()