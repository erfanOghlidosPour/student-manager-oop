#In the name of God 
import os
import student_manager_oop_random_access as smo_random_access
import student_manager_oop_sequential as smo_sequential
def main_list():
    print ("1. Add student.")
    print ("2. Remove student.")
    print ("3. Show student.")
    print ("4. Show all students.")
    print ("5. Login")
    print ("6. Exit.")
def random_access():
    while (True):
        main_list()
        request=input("Enter a number :")
        if request=="1":
            smo_random_access.add_student(input("Enter the user name:"),
                            input("Enter the password:"),
                            input("Enter the student name : "),
                              int(input("Enter the student age : ")),
                            float(input ("Enter the student score : ")))
        elif request=="2":
            if (smo_random_access.student_file.get_size()//smo_random_access.Student.SIZE==0):
                print("First you should add some students.")
            smo_random_access.remove_student(smo_random_access.get_index())
        elif request=="3":
            if (smo_random_access.student_file.get_size()//smo_random_access.Student.SIZE==0):
                print("First you should add some students.")

            smo_random_access.show_student(smo_random_access.students[smo_random_access.get_index()])
        elif request=="4":
            if (smo_random_access.student_file.get_size()//smo_random_access.Student.SIZE==0):
                print("First you should add some students.")

            smo_random_access.show_all_students()
        elif request=="5":
            if (smo_random_access.student_file.get_size()//smo_random_access.Student.SIZE==0):
                print("First you should add some students.")
            smo_random_access.login_web()

        elif request=="6":
            break
        else :
            print ("You should enter a number that it exist in list.")
#====main methods for run
#main app that work with list
def sequential_list():
    global students
    if os.path.exists(smo_sequential.FILE_NAME): 
        students = smo_sequential.read_lists_of_records()
    while (True):
        main_list()
        request=input("Enter a number :")
        if request=="1":
            smo_sequential.add_student(input("Enter the user name:"),
                            input("Enter the password:"),
                            input("Enter the student name : "),
                              input("Enter the student age : "),
                              input ("Enter the student score : "))
        elif request=="2":
            if (len(students)==0):
                print("First you should add some students.")
            smo_sequential.remove_student(smo_sequential.get_index())
        elif request=="3":
            if (len(students)==0):
                print("First you should add some students.")

            smo_sequential.show_student(students[smo_sequential.get_index()])
        elif request=="4":
            if (len(students)==0):
                print("First you should add some students.")

            smo_sequential.show_all_students()
        elif request=="5":
            if (len(students)==0):
                print("First you should add some students.")
            smo_sequential.login_web()

        elif request=="6":
            break
        else :
            print ("You should enter a number that it exist in list.")
    smo_sequential.write_json_file_of_lists()
#main app that work with dictionary
def sequential_dictionary():
    global students
    if os.path.exists(smo_sequential.FILE_NAME): 
        students = smo_sequential.read_dictionaries_of_records()
    while (True):
        main_list()
        request=input("Enter a number :")
        if request=="1":
            smo_sequential.add_student(input("Enter the user name:"),
                            input("Enter the password:"),
                            input("Enter the student name : "),
                              input("Enter the student age : "),
                              input ("Enter the student score : "))
        elif request=="2":
            if (len(students)==0):
                print("First you should add some students.")
            smo_sequential.remove_student(smo_sequential.get_index())
        elif request=="3":
            if (len(students)==0):
                print("First you should add some students.")

            smo_sequential.show_student(students[smo_sequential.get_index()])
        elif request=="4":
            if (len(students)==0):
                print("First you should add some students.")

            smo_sequential.show_all_students()
        elif request=="5":
            if (len(students)==0):
                print("First you should add some students.")
            smo_sequential.login_web()

        elif request=="6":
            break
        else :
            print ("You should enter a number that it exist in list.")
    smo_sequential.write_json_file_of_dictionries()

random_access()
sequential_dictionary()
sequential_list()