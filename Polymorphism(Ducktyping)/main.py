class Student_1:
    def study(self):
        print("I study and get good marks")
        
class Student_2:
    def study(self):
        print("I study and also play")

class Student_3:
    def study(self):
        print("I study")
        
def study_test(a):
    return a.study()

study_test(Student_1())
study_test(Student_2())
study_test(Student_3())
