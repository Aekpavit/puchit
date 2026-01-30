from student import Student

name = input("ชื่อนักเรียน: ")
score = int(input("คะแนน: "))

s = Student(name, score)
print(s.get_grade())
