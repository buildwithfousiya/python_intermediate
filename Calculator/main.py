print("Choose operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Enter your choice: "))
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

match choice:
    case 1:
        print ("Result : ",a+b)
    case 2:
        print ("Result : ",a-b)
    case 3:
        print ("Result : ",a8b)
    case 4:
        print ("Result : ",a/b if b!= 0 else "Zero Division Error")
    case _:
        print ("Invalid choice")