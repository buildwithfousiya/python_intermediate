
for i in range(1,8):
    k = 7-i
    for j in range(1,8):
        if(j <= 8-i):
            print(k,end="")
            k = k-1
        else:
            print(" ",end="")
    print()