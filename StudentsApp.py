#File: StudentsApp.py
#Name: Benjamin Hudson
#Last Updated: 11/09/2025
#Purpose: Accept Student Last Name, First Name, and GPA,
#   and Print if Student Made Honor Roll and/or Dean's List.

lastName = input("Please Enter Student's Last Name: (type 'ZZZ' to end) ")

while lastName != 'ZZZ':
    firstName = input("Please Enter Student's First Name: ")
    gPA = float(input("Please Enter Student's Current GPA:"))

    print(f"\nStudent: {firstName} {lastName}   GPA: {gPA}")

    if gPA > 3.5:
        print("This student has made the Dean's List and Honor Roll!")
    elif gPA > 3.25:
        print("This student has made the Honor Roll!")
    
    lastName = input("\nPlease Enter Next Student's Last Name: (type 'ZZZ' to end)")