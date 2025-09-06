for i in range(1,6):
    for j in range(1,10):
        if(6-i <= j and i+4 >= j):
            print("*",end="")
        else:
            print(" ",end="")
    print()
            