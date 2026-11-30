import csv

with open("students.csv","r",newline="") as file:
    reader = csv.DictReader(file)
    
    students = list(reader)
    
    total_students = len(students)
    marks = [int(student["marks"])for student in students]
    
    print("Student Summary")
    print("-" * 30)

    print("Total Students:", total_students)
    print("Total Marks:", sum(marks))
    print("Average Marks:", sum(marks) / total_students)
    print("Highest Marks:", max(marks))
    print("Lowest Marks:", min(marks))