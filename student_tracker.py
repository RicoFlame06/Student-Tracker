

def menu():

    print("1: Add Students")
    print("2: View Students")
    print("3: Calculate Average Grades")
    print("4: Find highest grades")
    print("5: Exit")

    try:
        int(input("Enter Options 1-5: "))

    except ValueError:
        print("Enter numbers 1-5")




menu()