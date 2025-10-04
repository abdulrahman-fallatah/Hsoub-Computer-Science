import sqlite3
import time
import datetime


class Manage:

    def main(self):
        print("Welcome to School System")
        while True:
            print(":::::::::\n"
                  "Main Menu\n"
                  ":::::::::\n"
                  "to add a student press a.\n"
                  "to add lesson to a student press l.\n"
                  "to add a new lesson to the system press n.\n"
                  "to delete a student press d.\n"
                  "to update a student information press u.\n"
                  "to show a student information press s.\n"
                  "to close the program press c.")
            option = input("choose one of the options: ")
            if option == "a":
                self.add_student()
            elif option == "l":
                self.add_lesson(None)
            elif option == "n":
                self.add_new_lesson()
            elif option == "d":
                self.delete_student()
            elif option == "u":
                self.update_student()
            elif option == "s":
                self.show_students()
            elif option == "c":
                return None
            else:
                print("please enter a valid option")

    def add_student(self):
        print("::::::::::::::\n"
              "adding student\n"
              "::::::::::::::\n"
        "Enter the student's information, or press c to cancel and go back to main menu")
        while True:
            first_name = input("Enter First Name: ")
            if first_name == "c":
                return None
            elif first_name.replace(" ", "").isalpha():
                break
            print("Invalid Entry, First Name must be in letters only")

        while True:
            last_name = input("Enter Last Name: ")
            if last_name == "c":
                return None
            elif last_name.replace(" ", "").isalpha():
                break
            print("Invalid Entry, Last Name must be in letters only")

        while True:
            age = input("Enter Age: ")
            if age == "c":
                return None
            elif age.isdigit():
                break
            print("Invalid Entry, Age must be in numbers")

        while True:
            class_name = input("Enter Class: ")
            if class_name == "c":
                return None
            break

        while True:
            reg_date = input("Enter Registration Date: ")
            if reg_date == "c":
                return None
            try:
                datetime.datetime.strptime(reg_date,"%m-%d-%Y")
                break
            except ValueError:
                print("Invalid Entry, Registration Date must be in MM-DD-YYYY format")

        exist = cursor.execute('''select * from Students where FirstName = ? and LastName = ? and Age = ? and Class = ? and RegDate = ?''',
                       (first_name, last_name, age, class_name, reg_date)).fetchone()
        if exist:
            print("Student Already Exist")
            return None
        else:
            try:
                cursor.execute('''insert into Students (FirstName, LastName, Age, Class, RegDate)
                values (?, ?, ?, ?, ?)''', (first_name, last_name, age, class_name, reg_date))
                print("Student Added Successfully")
                student_id = cursor.lastrowid
                conn.commit()
                time.sleep(1)
                return self.add_lesson(student_id)
            except Exception as e:
                return print(e)

    def add_lesson(self, student_id):
        print("::::::::::::::::::::::::\n"
              "adding lesson to student\n"
              "::::::::::::::::::::::::")
        if not student_id:
            exist = [str(row[0]) for row in cursor.execute('''select Student_id from Students''')]
            if exist: print(f'IDs: {exist}')
            else: print("IDs: [There're no students on the system currently]")

            student_id = input("Enter Student ID, or press c to cancel and go back to main menu: ")
            if student_id == "c":
                return None
            if student_id not in exist:
                print("There's no student with this ID")
                return self.add_lesson(None)
            print(cursor.execute('''select * from Students where Student_id = ?''', (student_id,)).fetchone())
            confirm = input("Is this the right student? press any key to continue, or press n to deny: ")
            if confirm == "n":
                return self.add_lesson(None)
        for row in cursor.execute('''select * from Lessons'''): print(row)
        valid_option = [row[0] for row in cursor.execute('''select Lesson_id from Lessons''').fetchall()]
        while True:
            lesson_id = int(input(
                "choose one of the options by typing its number, or press c to cancel and go back to main menu: "))
            if lesson_id == "c":
                return None
            elif lesson_id in valid_option:
                exist = cursor.execute('''select 1 from S_L where student_id = ? and Lesson_id = ?''',
                                       (student_id, lesson_id)).fetchone()
                if exist:
                    print("Student already have this lesson")
                elif not exist:
                    try:
                        cursor.execute('''insert into S_L (Student_id, Lesson_id) values (?, ?)''', (student_id, lesson_id))
                        print("Lesson Added Successfully")
                        conn.commit()
                    except Exception as e:
                        print(e)
                while True:
                    other = input("Do you want to add another lesson? y/n: ")
                    if other == "y":
                        return self.add_lesson(student_id)
                    elif other == "n":
                        return None
                    print("Invalid Entry)")
            print("Invalid Entry, Choose one of the options")

    def add_new_lesson(self):
        print(":::::::::::::::::\n"
              "adding new lesson\n"
              ":::::::::::::::::")
        while True:
            lesson_name = input("Enter Lesson Name, or press c to cancel and go back to main menu: ")
            if lesson_name == "c":
                return None
            elif lesson_name.replace(" ", "").isalpha():
                lesson_name = lesson_name.title()
                break

        exist = cursor.execute('''select Name from Lessons where Name = ?''', (lesson_name,)).fetchone()
        if exist:
            print("Lesson already Exist")
        else:
            try:
                cursor.execute('''insert into Lessons (Name) values (?)''', (lesson_name,))
                print("Lesson Added Successfully")
                conn.commit()
            except Exception as e:
                print(e)
        while True:
            other = input("Do you want to add another new lesson? y/n: ")
            if other == "y":
                return self.add_new_lesson()
            elif other == "n":
                return None
            print("Invalid Entry")

    def delete_student(self):
        print("::::::::::::::\n"
              "deleting student\n"
              "::::::::::::::")
        exist = [int(row[0]) for row in cursor.execute('''select Student_id from Students''')]
        if exist:
            print(f'IDs: {exist}')
        else:
            print("IDs: [There're no students on the system currently]")

        while True:
            sid = input("Enter Student ID, or press c to cancel and go back to main menu: ")
            if sid == "c":
                return None
            student_id = cursor.execute('''select Student_id from Students where Student_id = ?''', (sid,)).fetchone()
            if student_id:
                print(cursor.execute('''select * from Students where Student_id = ?''', (sid,)).fetchone())
                while True:
                    confirm = input("Do you want to delete this student? y/n: ")
                    if confirm == "y":
                        try:
                            cursor.execute('''delete from Students where Student_id = ?''', (sid,))
                            cursor.execute('''delete from S_L where Student_id = ?''', (sid,))
                            print("Student Deleted Successfully")
                            conn.commit()
                        except Exception as e:
                            print(e)
                        while True:
                            other = input("Do you want to delete another student? y/n: ")
                            if other == "y": return self.delete_student()
                            elif other == "n": return None
                            print("Invalid entry")
                    elif confirm == "n": return self.delete_student()
                    print("Invalid entry")
            elif not student_id:
                print("There's no student with this ID")

    def update_student(self):
        print("::::::::::::::\n"
              "updating student\n"
              "::::::::::::::")
        exist = [int(row[0]) for row in cursor.execute('''select Student_id from Students''')]
        if exist:
            print(f'IDs: {exist}')
        else:
            print("IDs: [There're no students on the system currently]")

        student_id = input("Enter Student ID, or press c to cancel and go back to main menu: ")
        if student_id == "c":
            return None
        exist = cursor.execute('''select Student_id from Students where Student_id = ?''', (student_id,)).fetchone()
        if not exist:
            print("There's no student with this ID")
            return self.update_student()
        print(cursor.execute('''select * from Students where Student_id = ?''', (student_id,)).fetchone())
        confirm = input("Do you want to update this student? y/n: ")
        if confirm == "n":
            return self.update_student()
        elif confirm != "y":
            print("Invalid entry")

        while True:
            first_name = input("Enter First Name: ")
            if first_name == "c":
                return None
            elif first_name.replace(" ", "").isalpha():
                break
            print("Invalid Entry, First Name must be in letters only")

        while True:
            last_name = input("Enter Last Name: ")
            if last_name == "c":
                return None
            elif last_name.replace(" ", "").isalpha():
                break
            print("Invalid Entry, Last Name must be in letters only")

        while True:
            age = input("Enter Age: ")
            if age == "c":
                return self.update_student()
            elif age.isdigit():
                break
            print("Invalid Entry, Age must be in numbers")

        while True:
            class_name = input("Enter Class: ")
            if class_name == "c":
                return self.update_student()
            break

        while True:
            reg_date = input("Enter Registration Date: ")
            if reg_date == "c":
                return None
            try:
                datetime.datetime.strptime(reg_date, "%m-%d-%Y")
                break
            except ValueError:
                print("Invalid Entry, Registration Date must be in MM-DD-YYYY format")

        try:
            cursor.execute('''update Students set Firstname = ?, Lastname = ?, Age = ?, Class = ?, RegDate = ? 
            where Student_id = ?''', (first_name, last_name, age, class_name, reg_date, student_id))
            print("Student information updated successfully")
            conn.commit()
        except Exception as e:
            print(e)
        while True:
            other = input("Do you want to update another student? y/n: ")
            if other == "y":
                return self.update_student()
            elif other == "n":
                return None
            print("Invalid Entry")

    def show_students(self):
        exist = [str(row[0]) for row in cursor.execute('''select Student_id from Students''').fetchall()]

        students = (cursor.execute('''select Student_id, Firstname, Lastname, Class from Students''').fetchall())
        if students: print(students)
        else:
            print("There're no students on the system currently")
            time.sleep(1.5)
            return None
        while True:
            student_id = input("Enter Student ID to show its details, or press c to cancel and go back to main menu: ")
            if student_id == "c":
                return None
            elif student_id in exist:
                try:
                    print(cursor.execute('''select Students.Student_id, Students.Firstname, Students.Lastname, Students.Age, Students.Class, Students.RegDate,
                    group_concat(Lessons.name, ', ')
                    from Students
                    left join S_L on S_L.Student_id = Students.Student_id
                    left join Lessons on Lessons.Lesson_id = S_L.Lesson_id
                    where Students.Student_id = ?
                    group by Students.Student_id''', (student_id,)).fetchone())
                except Exception as e:
                    print(e)
            else: print("There's no student with this ID")


if __name__ == '__main__':
    conn = sqlite3.connect('school_database.db')
    cursor = conn.cursor()

    Manage().main()

    conn.commit()
    conn.close()