# Program to calculate attendance percentage

classes_held = int(input("Enter total number of classes held: "))
classes_attended = int(input("Enter number of classes attended: "))

if classes_held == 0:
    print("No classes held. Attendance percentage cannot be calculated.")
else:
    attendance_percentage = (classes_attended / classes_held) * 100
    print(f"Attendance percentage: {attendance_percentage:.2f}%")
