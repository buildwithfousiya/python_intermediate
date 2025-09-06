for i in range(1,5):
    k = 1
    for j in range(1,8):
        if(j <= 5-i):
            print(chr(64+k), end="")
            k +=1 
        elif (j >= i+3):
            k -= 1
            print(chr(64+k), end="")
        else:
            print(" ",end="")
    print()
    
