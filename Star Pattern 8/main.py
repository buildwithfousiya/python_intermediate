for i in range(1,5):
    k = 1
    for j in range(1,8):
        if(j >= 5-i and i+3 >= j):
            print(k,end="")
            k= k+1 if j<4 else k-1
        else:
            print(" ",end="")
    print()