"""Student Academic Records Management"""
from pprint import pprint
central_student_records = {}

available_courses = {
    "CHM101": {"title": "General Chemistry I", "units": 2},
    "CHM107": {"title": "Chemistry Practical I", "units": 1},
    "CSC111": {"title": "Introduction to Computer Science", "units": 2},
    "GNS111": {"title": "Use of English", "units": 2},
    "MAT101": {"title": "Elementary Mathematics I", "units": 3},
    "MAT161": {"title": "Descriptive Statistics", "units": 2},
    "MAT163": {"title": "Probability I", "units": 2},
    "PHY101": {"title": "General Physics I", "units": 3},
    "PHY103": {"title": "General Physics III", "units": 2},
    "PHY107": {"title": "General Physics Practical I", "units": 1}
}
course_registered = {}


def get_non_empty_input(prompt):
    """Prompts the user until a non-empty input is provided."""
    user_input = input(prompt).strip()
    while not user_input:
        print("This field cannot be empty!")
        user_input = input(prompt).strip()
    return user_input


def student_info():
    """Collects and returns the student's personal and academic information."""
    student_name = get_non_empty_input("Enter Student's Name: ").title()
    email = get_non_empty_input("Enter Student's Email: ")
    level = get_non_empty_input("Enter Student's Level: ")
    programme_of_study = get_non_empty_input("Enter Student's Programme: ")
    faculty = get_non_empty_input("Enter Student's Faculty: ").title()
    department = get_non_empty_input("Enter Student's Department: ").title()
    return student_name, email, level, programme_of_study, faculty, department


def view_student_info(student_id):
    """Displays selected information about a registered student."""
    keep_viewing = True
    while keep_viewing:
        print("""\n===== VIEW STUDENT INFORMATION =====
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


def view_registered_courses(student_id):
    """Displays a student's registered courses and total credit units."""
    student_courses = course_registered.get(student_id)  # Returns a list
    if not student_courses:
        print("This student has not registered any courses.")
        return
    number_of_courses = 0
    total_units = 0
    for course_code in student_courses:
        course_details = available_courses.get(
            course_code)  # Returns a dictionary
        number_of_courses += 1
        total_units += course_details["units"]
        print(f"{course_code}: ")
        print(f"Title: {course_details['title']}")
        print(f"Unit: {course_details['units']}")
    print(f"\nTotal registered courses: {number_of_courses}")
    print(f"Total registered credit units: {total_units}")


def remove_registered_course(student_id):
    """Removes a registered course after user confirmation."""
    student_registered_courses = course_registered.get(student_id)
    attempt = 3

    if not student_registered_courses:
        print("This student has not registered any courses.")
        return

    while attempt > 0:
        course_selected = input(
            "Enter course code to remove: ").strip().upper()
        if course_selected not in student_registered_courses:
            attempt -= 1
            print("\nRegistered Courses:")
            for index, value in enumerate(student_registered_courses, start=1):
                print(f"{index}. {value}")
            print(
                f"{course_selected} is not registered by this student."
                "\nPlease select from the registered courses."
            )

            if attempt == 0:
                print("Maximum attempts reached. Returning to Course Management...")
                return
            print(f"\nAttempt remaining: {attempt}")
            continue

        # Removing selected course
        print(f"\nYou selected: {course_selected}")
        while True:
            # Ask whether to remove a course
            delete_confirmation = input(
                f"Are you sure you want to remove {course_selected}? (y/n): ").strip().lower()
            if delete_confirmation == "y":
                break
            elif delete_confirmation == "n":
                return
            else:
                print("Invalid response! Enter y or n.")

        student_registered_courses.remove(course_selected)
        print(f"\n{course_selected} has been removed successfully!")

        if not student_registered_courses:
            print("This student has no remaining registered courses!!")
            return

        # Displaying remaining courses
        print("Remaining Registered Courses:")
        for index, course in enumerate(student_registered_courses, start=1):
            print(f"{index}. {course}")

        # Ask whether to remove another course
        remove_again = input(
            "\nRemove another course? (y/n): ").strip().lower()
        if remove_again == "y":
            continue
        elif remove_again == "n":
            return
        else:
            print("Invalid response! Returning to Course Management...")
            return


def update_student_info(student_id):
    """Allows the user to update a registered student's information."""
    keep_updating = True
    while keep_updating:
        print("""\n!!Note you can only change the following information.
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
                            f"Current {selected_option}: {prev_info},\nNew {selected_option}: {updated_info}")
                        central_student_records[student_id][selected_option] = updated_info
                        print("Info updated successfully!✨")
                    elif confirm_update == "n":
                        print(f"{selected_option} remains unchanged!")
                    else:
                        print("Invalid response! Please enter Y or N.")


def find_or_update_student_info(student_id):
    """Provides options to view or update an existing student's information."""
    ask = True
    while ask:
        print("""\n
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
        else:
            print("Sorry you have entered and invalid option.")


# Start
def student_recorder():
    """Registers a new student and stores their information."""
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


def course_registration(student_id):
    """Registers available courses for an existing student."""
    if student_id not in course_registered:
        course_registered[student_id] = []

    while True:
        # Register the course
        course_code = input("Enter student's course code: ").strip().upper()

        if course_code in available_courses:
            # validate course
            if course_code not in course_registered[student_id]:
                course_registered[student_id].append(course_code)
                print(f"{course_code} registered successfully!")

                while True:
                    # Ask whether to register another course
                    register_another = input(
                        "\nRegister another course? (y/n): "
                    ).strip().lower()

                    if register_another == "y":
                        break
                    elif register_another == "n":
                        return
                    else:
                        print("Invalid response! Enter y or n.")
            else:
                print("Duplicate course code!")
                print(f"{course_code} has already been registered by this student.")
        else:
            print("Invalid course code. Please try again.")
            print("Available Courses:\n")
            for code, details in available_courses.items():
                print(f"{code} - {details['title']}")


def find_student():
    """Searches for a student using their student ID."""
    student_id = input("Enter student ID: ").strip()
    if len(student_id) == 0:
        print("Please enter a valid ID.")
    elif student_id in central_student_records:
        print("Finding...\nStudent found successfully!")
        find_or_update_student_info(student_id)
    else:
        print("This ID does not exist!")


def course_management():
    """Provides course management options for an existing student."""
    open_management = False
    print("""\n===== COURSE MANAGEMENT ACCESS =====
  Before entering Course Management,
  Please provide the Student ID.""")

    retry_count = 0
    while True:
        # 1. Request Student ID
        student_id = input("Enter Student ID: ").strip()

        if student_id in central_student_records:
            open_management = True
            break
        else:
            retry_count += 1
            if retry_count >= 3:
                print("Maximum attempts reached. Returning to main menu...")
                break
            print("Student ID not found. Please check the ID and try again.")

    # 2. Display Course Management menu
    while open_management:
        print(f"""===== COURSE MANAGEMENT =====
    Student ID: {student_id}
    1. Register a Course
    2. View Registered Courses
    3. Remove a Registered Course
    4. Return to Main Menu""")
        choice = input("Enter choice(1, 2, 3, ...): ").strip()
        if choice == "1":
            course_registration(student_id)
        elif choice == "2":
            view_registered_courses(student_id)
        elif choice == "3":
            remove_registered_course(student_id)
        elif choice == "4":
            break
        else:
            print("No option selected. Please enter a number from 1 to 4.")


def main_menu():
    """Displays the main menu and handles the user's selections."""
    while True:
        print("""\n===== UNIVERSITY STUDENT RECORDS MANAGEMENT SYSTEM =====
        1. Register New Student
        2. Find / Manage Existing Student
        3. Course Management
        4. Exit""")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            student_recorder()
        elif choice == "2":
            find_student()
        elif choice == "3":
            course_management()
        elif choice == "4":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Please try again.")


# def student_results()
if __name__ == "__main__":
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
