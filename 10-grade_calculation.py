marks1 = int(input("Enter marks of subject 1: "))
marks2 = int(input("Enter marks of subject 2: "))
marks3 = int(input("Enter marks of subject 3: "))


total = marks1 + marks2 + marks3

print("Total marks:", total)

if total >= 90:
    print("Grade: A+")
elif total >= 80:
    print("Grade: A")
elif total >= 70:
    print("Grade: A-")
elif total >= 60:
    print("Grade: B+")
elif total >= 50:
    print("Grade: B")
elif total >= 40:
    print("Grade: C")
else:
    print("Fail")
