students = {
    "Murad": 95,
    "Valid": 82,
    "Elmir": 90
}
while True:
    print("===== Student Database =====")
    print("1. Show all students")
    print("2. Search student")
    print("3. Update score")
    print("4. Add student")
    print("5. Exit")
    try:
        n = int(input("Choose an option: "))
    except ValueError:
        print("Please enter a valid option.")
        continue
    if n == 1:
        for name, score in students.items():
            print(f"{name} - {score}")
    elif n == 2:
        name = input("Enter student's name: ")
        score = students.get(name)
        if score is None:
            print("Student not found.")
        else:
            print(f"{name}'s score: {score}")
    elif n == 3:
        name = input("Enter student's name: ")
        if students.get(name) is None:
            print("Student not found.")
        else:
            try:
                newscore = int(input("Enter new score:"))
                if newscore < 0 or newscore > 100:
                    print("Score must be between 0 and 100.")
                else:
                    students[name] = newscore
                    print("Score updated successfully.")
            except ValueError:
                print("Please enter a valid number.")
                continue
    elif n == 4:
        newname = input("Enter a new name: ")
        if students.get(newname) is None:
            try:
                newscore = int(input("Enter a new score: "))
                if newscore < 0 or newscore > 100:
                    print("Score must be between 0 and 100.")
                else:
                    students[newname] = newscore
                    print("Student added successfully.")
            except ValueError:
                print("Please enter a valid number.")
                continue
        else:
            print("Student already exists.")
    elif n == 5:
        print("Goodbye!")
        break