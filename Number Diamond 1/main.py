k = 0
for i in range(1,8):
    flag = 1
    k= k+1 if i <= 4 else k-1
    for j in range(1,8):
        if(j >= 5-k and j <= k+3 and flag == 1):
            print("*",end="")
            flag = 0
        else:
            print(" ",end="")
            flag = 1
    print()
    