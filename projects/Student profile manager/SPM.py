student = {
    "name": "Siddhi",
    "age": 18,
    "course":  "Python",
    "CGPA" : 9.8,
    "college": "SRM University"
    }
detail = input("Enter the detail you want to know about student: ")
if detail not in student:
    print("Detail not found.")
else:
    student_detail = student.get(detail)
    print(student_detail)
print("\nAll Student Details:")
for key, value in student.items():
    print(key, ":", value)
update_detail = input("\nWhich detail do you want to update? ")

if update_detail in student:
    new_value = input("Enter the new value: ")
    student[update_detail] = new_value
    print("Detail updated successfully!")
else:
    print("Detail not found.")
new_detail = input("\nEnter a new detail to add: ")
new_value = input("Enter its value: ")

student[new_detail] = new_value

print("New detail added successfully!")
delete_detail = input("\nWhich detail do you want to delete? ")

if delete_detail in student:
    student.pop(delete_detail)
    print("Detail deleted successfully!")
else:
    print("Detail not found.")
while True:
    choice = input("enter your choice: ")
    if choice == "1":
        print("Update Student Details:")
    elif choice == "2":
        print("all Student Details:")
    elif choice == "3":
        print("Add New Student Detail:")
    elif choice == "4":
        print("Delete Student Detail:")
    elif choice == "5":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")