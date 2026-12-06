print("Python and Bash Assignment")

print("2. Student Grades")

studentGrades = dict()

studentGrades["Vibhanshu"] = "A"
studentGrades["Shivaay"] = "B"
studentGrades["Rahul"] = "D"

#update the existing keys
studentGrades["Shivaay"] = "C"

for key, value in studentGrades.items():
    print("Name:", key, "and his Grade :", value)

    if key == "Shivaay":
        studentGrades[key] = "A"
        print("Grade change of student", key, "from", value, "to", studentGrades[key])



