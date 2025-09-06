k = 0
for i in range(1,10):
    k= k+1 if i <= 5 else k-1
    for j in range(1,6):
        if(j >= 6-k):
            print("*",end="")
        else:
            print(" ",end="")
    print( )