import json
import sys
import random

file_path = "student_data.json"
students = {}

def startup():
    global students
    try:
        with open(file_path, "r") as json_file:
            students = json.load(json_file)
            students = {int(k): v for k, v in students.items()}
            print("> File loaded successfully")
    except FileNotFoundError:
        write()
    except json.decoder.JSONDecodeError:
        print("> Decode error: file might be corrupted. Creating empty file")
        write()

def value_num_error():
    return "> Please input a numerical value."

def value_error():
    return "> Please input a valid option."

def student_availability_error():
    if retry_menu("Student does not exist"):
        return True
    else:
        return False

def student_id_len_error():
    return "> Student ID should be 6 digits"

def enter_prompt():
    return "Press Enter to continue: "

def write():
    with open(file_path, "w") as json_file:
        json.dump(students, json_file, indent=4)
        print("> File created successfully")

def generate_id():
    ran_gen_id = random.randint(111111, 999999)
    return ran_gen_id

def student_id_len_check(student_id):
    if len(str(student_id)) == 6:
        return True
    else:
        return False

def student_availability_check(student_id):
    if student_id in students:
        return True
    else:
        return False

def retry_menu(message):
    print(f"> {message}")
    match input("Press X to retry or Enter to cancel: ").upper():
        case "X":
            return False
        case "":
            return True
        case _:
            print(value_error())
            return None

def view_students():
    total_students = 0
    if students:
        for stu_id, details in students.items():
            total_students += 1
            student_id = stu_id
            student_name = details["name"]
            student_course = details["course"]
            print(f"{student_id}: {student_name} - {student_course}")

        print(f"> Total of {total_students} student(s) found")
        input(enter_prompt())
    else:
        print("> No students found")
        input(enter_prompt())

def add_students():
    while True:
        while True:
            student_id = generate_id()
            if student_availability_check(student_id):
                continue
            else:
                break

        student_name = input("Enter student name: ").title()
        student_course = input("Enter student course: ").upper()

        print("> Is this information correct?")
        print(f"{student_id}: {student_name} - {student_course}")

        while True:
            match input("Press Y to continue or N to edit: ").upper():
                case "Y":
                    students[student_id] = {
                        "name": student_name,
                        "course": student_course
                    }
                    print(f"> Student {student_id} added successfully")
                    input(enter_prompt())
                    return
                case "N":
                    break
                case _:
                    print("> Please enter a valid option")

def remove_students():
    while True:
        try:
            student_id = int(input("Enter 6-digit student ID: "))
            if student_id_len_check(student_id):
                if student_availability_check(student_id):
                    del students[student_id]
                    print("> Student deleted successfully.")
                    input(enter_prompt())
                    break
                else:
                    if student_availability_error():
                        return
            else:
                print(student_id_len_error())
        except ValueError:
            print(value_num_error())

def update_student():
    while True:
        try:
            student_id = int(input("Enter 6-digit student ID: "))
            if student_id_len_check(student_id):
                if student_availability_check(student_id):
                    while True:
                        print(f"{student_id}: {students[student_id]["name"]} - {students[student_id]["course"]}")
                        print("1. Change Name \n2. Change Course \n3. Change Grade \n4. Back to main menu")
                        try:
                            match int(input("Enter your choice: ")):
                                case 1:
                                    change_student_name(student_id)
                                    return
                                case 2:
                                    change_student_course(student_id)
                                    return
                                case 3:
                                    if change_student_grade(student_id):
                                        return
                                case 4:
                                    return
                                case _:
                                    print(value_error())
                        except ValueError:
                            print(value_num_error())
                else:
                    if student_availability_error():
                        return
            else:
                print(student_id_len_error())
        except ValueError:
            print(value_num_error())

def change_student_name(student_id):
    student_name = input("> Enter student name: ").title()

    students[student_id]["name"] = student_name
    print("> Student name saved")
    input(enter_prompt())

def change_student_course(student_id):
    student_course = input("> Enter student course: ").upper()
    students[student_id]["course"] = student_course
    print("> Student course saved")
    input(enter_prompt())

def change_student_grade(student_id):
    while True:
        try:
            display_grade(student_id)
            print("------------------------------")
            print("1. Add Subject \n2. Remove Subject \n3. Edit Grade \n4. Return to Main Menu")

            match int(input("Enter your choice: ")):
                case 1:
                    if add_subject(student_id):
                        return None
                case 2:
                    if remove_subject(student_id):
                        return None
                case 3:
                    if edit_grade(student_id):
                        return None
                case 4:
                    return True
                case _:
                    print(value_error())
        except ValueError:
            print(value_num_error())
        except KeyError:
            print("> No grades available")
            input(enter_prompt())
            break

def search_students():
    while True:
        try:
            student_id = int(input("Enter 6-digit student ID: "))
            if student_id_len_check(student_id):
                if student_availability_check(student_id):
                    print(f"{student_id}: {students[student_id]["name"]} - {students[student_id]["course"]}")
                    input(enter_prompt())
                    return
                else:
                    if student_availability_error():
                        return
            else:
                print(student_id_len_error())
        except ValueError:
            print(value_num_error())

def display_grade(student_id):
    count = 0
    gwa = float(0)
    print("------------------------------")
    print(f"{student_id}: {students[student_id]["name"]} - {students[student_id]["course"]}")
    for subjects in students[student_id]["grades"]:
        if not students[student_id]["grades"][subjects] == 0:
            print(f"{subjects}: {students[student_id]["grades"][subjects]}")
            count += 1
            gwa += students[student_id]["grades"][subjects]
        else:
            print(f"{subjects}: None")

    print()
    gwa_final = gwa / count
    print(f"Original: {gwa_final}")
    print(f"GWA: {gwa_final:.2f}")

def view_grades():
    while True:
        print("1. Search a student \n2. View all")
        try:
            match int(input("Enter your choice: ")):
                case 1:
                    if view_grade_search():
                        return
                case 2:
                    if view_grade_all():
                        return
                case _:
                    print(value_error())
        except ValueError:
            print(value_num_error())

def view_grade_search():
    while True:
        try:
            student_id = int(input("Enter 6-digit student ID: "))
            if student_id_len_check(student_id):
                if student_availability_check(student_id):
                    try:
                        display_grade(student_id)
                    except KeyError:
                        print("> No grades available")
                    input(enter_prompt())
                    return True
                else:
                    if student_availability_error():
                        return True
            else:
                print(student_id_len_error())
        except ValueError:
            print(value_num_error())

def view_grade_all():
    for student_id in students:
        try:
            display_grade(student_id)
        except KeyError:
            print("> No grades available")

    input(enter_prompt())
    return True

def add_subject(student_id):
    while True:
        subject = input("Enter subject to add: ")
        if subject.replace(" ", "").isalpha():
            if not subject in students[student_id]["grades"]:
                students[student_id]["grades"][subject] = 0
                print(f"> {subject} added successfully")
                input(enter_prompt())
                break
            else:
                if retry_menu(f"{subject} already exists"):
                    return True
        else:
            print(f"> {subject} is not a valid subject name")

def remove_subject(student_id):
    while True:
        subject = input("Enter subject to remove: ")
        if subject.replace(" ", "").isalpha():
            if subject in students[student_id]["grades"]:
                del students[student_id]["grades"][subject]
                print(f"{subject} successfully deleted")
                input(enter_prompt())
                break
            else:
                if retry_menu(f"{students[student_id]["name"]} is not enrolled in {subject}"):
                    return True
        else:
            print(f"> {subject} is not a valid subject name")

def edit_grade(student_id):
    while True:
        subject = input("Enter subject to edit: ")
        if subject.replace(" ", "").isalpha():
            if subject in students[student_id]["grades"]:
                while True:
                    try:
                        students[student_id]["grades"][subject] = float(input("Enter new grade: "))
                        print(f"> {subject} updated successfully")
                        return True
                    except ValueError:
                        print(value_num_error())
            else:
                if retry_menu(f"{students[student_id]["name"]} is not enrolled in {subject}"):
                    return True
        else:
            print(f"> {subject} is not a valid subject name")

startup()

def main():
    while True:
        print("------------------------------")
        print("Nigga Management System")
        print("------------------------------")
        print(
            "1. Add Student \n2. View Students \n3. Delete Student \n4. Update Student \n5. Search Student \n6. View Grades \n7. Exit")
        print("------------------------------")

        try:
            match int(input("Enter your choice: ")):
                case 1:
                    add_students()
                case 2:
                    view_students()
                case 3:
                    remove_students()
                case 4:
                    update_student()
                case 5:
                    search_students()
                case 6:
                    view_grades()
                case 7:
                    write()
                    sys.exit()
                case _:
                    print(value_error())

        except ValueError:
            print(value_num_error())

if __name__ == "__main__":
    main()
