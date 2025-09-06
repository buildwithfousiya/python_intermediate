mark = int(input("Enter the mark of the student: "))
if(mark <= 100 and mark >= 90):
    print("The grade is A")
elif(mark <= 89 and mark >= 80):
    print("The grade is B")
elif(mark <= 79 and mark >= 70):
    print("The grade is C")
elif(mark <= 69 and mark >= 60):
    print("The grade is D")
else:
    print("Fail")