k = 0
for i in range(1, 18):
    x = 1 
    k = k+1 if i <= 9 else k-1
    for j in range(1, 10):
        if(j >= 6-k  and j <= k+4):
            print(x,end="")
            x += 1
        else:
            print(" ",end="")
    print()