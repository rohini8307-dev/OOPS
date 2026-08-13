class Student:
    def __init__(self,name,rollNumber):
        self.name=name
        self.rollNumber=rollNumber
        self.__marks=[]
    def set_marks(self,marks):
        if len(marks)!=5:
            print("Marks must be of 5 subjects")
            return
        for mark in marks:
            if mark<0 or mark>100:
                print("Marks must be between 0 and 100")
                return
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def get_total(self):
        return sum(self.__marks)
    def get_average(self):
        return sum(self.__marks)/len(self.__marks)
    def get_grade(self):
        average=self.get_average()
        if average>=90:
            return "A"
        elif average>=80:
            return "B"
        elif average>=70:
            return "C"
        elif average>=60:
            return "D"
        else:
            return "E"
s=Student("Riyaz",1)
s.set_marks([90,80,70,60,50])
print(s.get_total())
print(s.get_average())
print(s.get_grade())
    