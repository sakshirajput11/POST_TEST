# students = {"Sakshi", "Rahul", "Minakshi", "Rudra", "Rahul", "Saloni", "Saloni", "Ansh"}
# print(students)
# students.add("Hitu")
# students.add("Anjali")
# print(students)

marks = {
    "Sakshi" : 89,
    "Rahul"  : 78,
    "Saloni" : 67,
    "Ansh"   : 49

}

for i in marks:
    if marks >=75:
        print("Distinction")
    elif marks >=60:
        print("Pass")
    elif marks <60:
        print("Fail")
    else:
        print("Invalid")