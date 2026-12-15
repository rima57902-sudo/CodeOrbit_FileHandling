
# CodeOrbit Python Internship
# Project 4: File Handling Mini Project

# Function to add a note
def add_note():
    note = input("Enter your note: ")

    with open("student_notes.txt", "a") as file:
        file.write(note + "\n")

    print("Note saved successfully!")


# Function to view saved notes
def view_notes():
    try:
        with open("student_notes.txt", "r") as file:
            content = file.read()

            if content:
                print("\nYOUR SAVED NOTES:")
                print(content)
            else:
                print("No notes available!")

    except FileNotFoundError:
        print("No notes file found. Add a note first!")


# Main menu
while True:
    print("\n===== STUDENT NOTES MANAGER =====")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_note()

    elif choice == "2":
        view_notes()

    elif choice == "3":
        print("Thank you for using Student Notes Manager!")
        break

    else:
        print("Invalid choice! Please try again.")
