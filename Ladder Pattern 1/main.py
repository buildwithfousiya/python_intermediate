# *
# *2
# **
# **2x2

# *
# *2
# ***
# ***
# ***3x3

# *
# *2
# ****
# ****
# ****
# ****4x4

for i in range(1,4):
    
    for j in range(1,3):
        print("*")
        
    for k in range(1,i+2):
        for l in range(1,i+2):
            print("*",end="")
        print()