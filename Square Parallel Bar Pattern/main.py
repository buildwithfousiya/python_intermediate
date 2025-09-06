n = 5
for i in range(n+1):
    for j in range(n+1):
        if(j == 0 or j == n-1):
            print("*",end="")
        else:
            print(" ",end='')
    print()