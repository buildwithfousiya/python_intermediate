for  i in range(1, 6):
    k = 1
    for j in range(1, 10):
        if(i <= j and j <= 10 - i):
            print(k,end="")
            k += 1
        else:
            print(" ",end="")
    print()