students = []


def menu():

    print("1: Add Students")
    print("2: View Students")
    print("3: Calculate Average Grades")
    print("4: Find highest grades")
    print("5: Exit")

    try:
        userChoice = int(input("Enter Options 1-5: "))
        return userChoice

    except ValueError:
        print("Enter numbers 1-5")






def addStudents():

    while True:

        try:

            studentName = input("Student Name: ")

            
            if any(char.isdigit() for char in studentName):
                print("Invalid Name")

            else:

                studentGrade = int(input("Grade: "))



                if studentGrade < 0 or studentGrade > 100:
                    print("Invalid Grade")


                else:
                    student = [studentName, studentGrade]  # New list to make seperate lists possible inside expenses list

                    students.append(student) # New list added to the original list

                    print("Items Added!")

                    break

            
        except ValueError:

            print("Invalid Input")






def viewStudents(): # Views each expense (reciept)

    print("Current Expenses:")   

    for student in students: #Iterates and loops through expenses for expense lists

        print("")

        print("Student Name: ",student[0])
        print("Student Grade: ",student[1])

        print("")




def averageGrades():
             
    total = 0
    count = 0

    for student in students:
        total += student[1]
        count += 1

    if count > 1:
        mean = total / count
    else:
        mean = 0

    print("Average Grades: ", mean)


def highestGrades():

    max = None

    for student in students:

        if max is None or max < student[1]:
            max = student[1]

    print("Highest Grade: ")
    print(student[0])        
    print(max)








    






while True:

    userChoice = menu()

    if userChoice == 1:
        addStudents()


    elif userChoice == 2:
        viewStudents()

    elif userChoice == 3:
        averageGrades()

    elif userChoice == 4:
        highestGrades()