
name = input("Enter Student Name: ")

maths = int(input("Enter Mathematics Mark: "))
python = int(input("Enter Python Mark: "))
chemistry = int(input("Enter Chemistry Mark: "))

total = maths + python + chemistry
average = total / 3

print("\n----- STUDENT MARKS REPORT -----")
print("Student Name:", name)
print("Mathematics:", maths)
print("Python:", python)
print("Chemistry:", chemistry)
print("Total Marks:", total)
print("Average:", average)

if average >= 80:
    print("Grade: A")
elif average >= 60:
    print("Grade: B")
elif average >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")
