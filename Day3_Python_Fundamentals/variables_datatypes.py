# Variables and common Python data types
student_name = input("Enter your name: ")
age = int(input("Enter your age: "))
cgpa = float(input("Enter your CGPA: "))
is_student = True

print("\nStudent details")
print("Name:", student_name, "| Type:", type(student_name).__name__)
print("Age:", age, "| Type:", type(age).__name__)
print("CGPA:", cgpa, "| Type:", type(cgpa).__name__)
print("Is student:", is_student, "| Type:", type(is_student).__name__)
