student_name = input("Enter Student Name: ")
marks = float(input("Enter Marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
else:
    grade = "D"

print("\nStudent Grade Report")
print("Name:", student_name)
print("Marks:", marks)
print("Grade:", grade)