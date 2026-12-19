"""Student Academic Records Management"""
from pprint import pprint
central_student_records = {}
print("""Hello What can I help you with!
""")

# def get_non_empty_input(prompt):
#     user_input = input(prompt).strip()
#     while len(user_input) == 0:
#         print("This field cannot be empty!")
#         user_input = input(prompt).strip()
#     return user_input


def student_info():
    """Collects student details"""
    student_details = []
    for badge in ["Full-Name", "Email", "Level", "Programme", "Faculty", "Department"]:
        details = input(f"Enter student's {badge}: ").strip()
        while len(details) == 0:
            print(f"Student {badge} cannot be empty!")
            details = input(f"Enter student's {badge}: ").strip()
        student_details.append(details)
    student_name = student_details[0].title()
    email = student_details[1]
    level = student_details[2]
    programme_of_study = student_details[3]
    faculty = student_details[4].title()
    department = student_details[5].title()
    return student_name, email, level, programme_of_study, faculty, department


def view_student_info(student_id):
    """Displays student information"""
    keep_viewing = True
    while keep_viewing:
        print("""===== VIEW STUDENT INFORMATION =====
        1. Student Name
        2. Email Address
        3. Level
        4. Programme
        5. Faculty
        6. Department
        7. All Student Information
        8. Exit Viewing Page""")
        choice = input("Enter choice(1, 2, 3, ...): ").strip()
        menu_options = {
            "1": "name",
            "2": "email",
            "3": "level",
            "4": "programme",
            "5": "faculty",
            "6": "department",
            "7": "all",
            "8": "exit"
        }
        selected_field = menu_options.get(choice)
        if selected_field == "all":
            pprint(central_student_records[student_id])
        elif selected_field is None:
            print("Sorry, you just entered an invalid choice.")
        elif selected_field == "exit":
            keep_viewing = False
        else:
            print(central_student_records[student_id][selected_field])
    # return selected_field


def update_student_info(student_id):
    """Updates student information"""
    keep_updating = True
    while keep_updating:
        print("""!!Note you can only change the following information.
        ===== UPDATE STUDENT INFORMATION =====
        1. Student Name
        2. Email Address
        3. Level
        4. Programme
        5. Faculty
        6. Department
        7. Exit Updating Page""")
        choice = input("Enter choice(1, 2, 3, ...): ").strip()
        menu_options = {
            "1": "name",
            "2": "email",
            "3": "level",
            "4": "programme",
            "5": "faculty",
            "6": "department",
            "7": "exit"
        }
        selected_option = menu_options.get(choice)
        if selected_option is None:
            print("Sorry, looks like you have entered an invalid choice!")
        elif selected_option == "exit":
            keep_updating = False
        else:
            prev_info = central_student_records[student_id][selected_option]
            updated_info = input(f"Enter new {selected_option}: ").strip()
            if len(updated_info) == 0:
                print("New information cannot be empty!")
            else:
                if updated_info == prev_info:
                    print("You just entered the same information!")
                else:
                    confirm_update = input(
                        "Do you want to save this change (Y/N)? ").lower().strip()
                    if confirm_update == "y":
                        print(
                            f"Current {selected_option}: {prev_info}\nNew {selected_option}: {updated_info}")
                        central_student_records[student_id][selected_option] = updated_info
                        print("Info updated successfully!✨")
                    elif confirm_update == "n":
                        print(f"{selected_option} remains unchanged!")
                    else:
                        print("Invalid response! Please enter Y or N.")


def find_or_update_student_info(student_id):
    """Provides student management options"""
    ask = True
    while ask:
        print("""
        ===== STUDENT MANAGEMENT =====
        1. View Student Information
        2. Update Student Information
        3. Exit Student Management Page""")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            view_student_info(student_id)
        elif choice == "2":
            update_student_info(student_id)
        elif choice == "3":
            ask = False
            print("Returns to the main(starting) menu")
        else:
            print("Sorry you have entered and invalid option.")


# Start
def student_recorder():
    """Registers students"""
    student_id = input("Enter student ID: ").strip()
    if len(student_id) == 0:
        print("Please enter a valid ID!")
    elif student_id in central_student_records:
        print("The student ID already exists!")
    else:
        name, email, level, programme, faculty, department = student_info()
        student_record = {
            "name": name,
            "email": email,
            "level": level,
            "programme": programme,
            "faculty": faculty,
            "department": department
        }
        central_student_records[student_id] = student_record
        print(
            f"Student registered successfully✨\nID: {student_id}\nName: {name}")


def find_student():
    """Finds a student by ID"""
    student_id = input("Enter student ID: ").strip()
    if len(student_id) == 0:
        print("Please enter a valid ID.")
    elif student_id in central_student_records:
        print("Finding...\nStudent founded successfully!")
        find_or_update_student_info(student_id)
        # pprint(find_or_update)
    else:
        print("This ID does not exist!")


def main_menu():
    """Displays the main menu and handles the user's choices."""
    while True:
        print("""===== UNIVERSITY STUDENT RECORDS MANAGEMENT SYSTEM =====
        1. Register New Student
        2. Find / Manage Existing Student
        3. Exit""")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            student_recorder()
        elif choice == "2":
            find_student()
        elif choice == "3":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Please try again.")


# def course_registered()
# def student_results()
main_menu()


# print("Student found, enter which information to retreive.")

# pprint(central_student_records)

# IDs = []
# student_name = "Aremu Fatiu"
# department = "Physics"
# faculty = "Science"
# Programme_of_study = "B.Sc. Physics"
# level = "100 Level"
# email = "john@example.com"
# input("Enter student's Full-Name: ")
# 260571010-Aremu Fatiu Akorede-aremufatiu258@gmail.com-100-B.Sc.-Science-Physics
