k = 0
for i in range(1,5):
    k = i
    for j in range(1,8):
        if(j >= 5-i and j <= i+3):
            print(k,end="")
            k = k+1 if j<4 else k-1
        else:
            print(" ",end="")
    print()