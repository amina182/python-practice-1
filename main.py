name = input("Enter student name: ")
math = float(input("Enter Math grade: "))
physics = float(input("Enter Physics grade: "))
python = float(input("Enter Python grade: "))

average = (math + physics + python) / 3
scholarship = 35000 if average >= 90 else 0
gpa = average / 25


print("=" * 20)
print("STUDENT REPORT CARD")
print("=" * 20)
print("Student : " + name)
print("Math : " + str(math))
print("Physics : " + str(physics))
print("Python : " + str(python))
print("-" * 20)
print("Average : " + str(round(average, 2)))
print("GPA : " + str(round(gpa, 2)))
print("Scholarship : " + str(scholarship) + " KZT")
print("=" * 20)


print("Scholarship granted:", average >= 90)
print("Perfect score:", math == 100 and physics == 100 and python == 100)