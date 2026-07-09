#In the name of God

import struct
import os
class Student:
    FORMAT="50s50s20sHf" 
    SIZE=struct.calcsize(FORMAT)
    def __init__(self,user_name,password,name,age,score):
        self.user_name=user_name
        self.password=password
        self.name=name
        self.age=age
        self.score=score
    def __repr__(self):
        return f"name : {self.name} , age : {self.age}, score : {self.score} , user name : {self.user_name} , password : {self.password}"

class StudentFile:
    def __init__(self,file_name):
        self.file_name=file_name
    def write_record(self,student):
        with open (self.file_name,"ab") as file:
            file.write(struct.pack(Student.FORMAT,student.user_name.encode(),student.password.encode(),student.name.encode(),student.age,student.score))            
    def show_record(self,index):
        
        with open (self.file_name,"rb") as file:
            file.seek(index*Student.SIZE)
            data=file.read(Student.SIZE)
        user_name , password , name , age , score = struct.unpack(Student.FORMAT,data)
        user_name=user_name.decode().rstrip("\x00")
        password=password.decode().rstrip("\x00")
        name=name.decode().rstrip("\x00")
        return Student(user_name , password, name , age , score)
    def delet_record(self,index):
        
        with open(self.file_name,"r+b")as file:
            file.seek(0,2)
            file_size=file.tell()//Student.SIZE
            for i in range (index,file_size-1) :
                file.seek((i+1)*Student.SIZE)
                data=file.read(Student.SIZE)
                file.seek(i*Student.SIZE)
                file.write(data)
            file.truncate(file_size-Student.SIZE)
    def get_size(self):
        if not os.path.exists(self.file_name):
            return 0
        with open(self.file_name,"rb")as file:
            file.seek(0,2)
            return file.tell()
    def exist_user_name(self,user_name):
        file_size=0
        if os.path.exists(self.file_name):
            with open (self.file_name,"rb")as file:
                file.seek(0,2)
                file_size=file.tell()
        if file_size==0:
            return False
        for i in range (0,file_size//Student.SIZE):
            if self.show_record(i).user_name==user_name:
                return True
        return False        

FILE="students.dat"
student_file=StudentFile(FILE)

def add_student(user_name,password,name , age , score):
    if (student_file.exist_user_name(user_name)):
        print ("This user name is exist")
        return 0
    student_file.write_record(Student(user_name,password,name,age,score))
def show_student(student):
    print ("name = "+ student.name +", age = "+ str(student.age) + ", score = " +str(student.score)
           +", user_name = "+student.user_name+", password = "+student.password)
def show_students():
    for i in range (0,student_file.get_size()//Student.SIZE):
        print(str(i+1)+" : ")
        show_student(student_file.show_record(i))
def get_index():
    if (len(students)==0):
        return 0
    condition=True
    index=""
    while (condition):
        condition=False
        index=input("Enter index of book 1-"+str(student_file.get_size()//Student.SIZE)+":")
        if (len(index)==0):
            condition=True
            continue
        for i in range (len(index)):
            condition1=(index[i] in "1234567890")
            if False==bool(condition1):
                condition=True
        if condition==True :
            continue
        index=int(index)
        if (index>student_file.get_size()//Student.SIZE or index<1):
            condition = True
    return index-1
def remove_student(index):
    global students
    if (type(index)!= int):
        return 0
    if (index<0 or index >= student_file.get_size()//Student.SIZE):
        return 0
    student_file.delet_record(index)
def main_list():
    print ("1. Add student.")
    print ("2. Remove student.")
    print ("3. Show student.")
    print ("4. Show all students.")
    print ("5. Login")
    print ("6. Exit.")
def main_app():
    
    while (True):
        main_list()
        request=input("Enter a number :")
        if request=="1":
            add_student(input("Enter the user name:"),
                            input("Enter the password:"),
                            input("Enter the student name : "),
                              int(input("Enter the student age : ")),
                            float(input ("Enter the student score : ")))
        elif request=="2":
            if (student_file.get_size()//Student.SIZE==0):
                print("First you should add some students.")
            remove_student(get_index())
        elif request=="3":
            if (student_file.get_size()//Student.SIZE==0):
                print("First you should add some students.")

            show_student(students[get_index()])
        elif request=="4":
            if (student_file.get_size()//Student.SIZE==0):
                print("First you should add some students.")

            show_students()
        elif request=="5":
            if (student_file.get_size()//Student.SIZE==0):
                print("First you should add some students.")
            login_web()

        elif request=="6":
            break
        else :
            print ("You should enter a number that it exist in list.")

def login_web():
    login(input ("Enter the user name:")
    ,input ("Enter password:"))
def login(user_name,password):
    for i in range (0,student_file.get_size()//Student.SIZE):
        student=student_file.show_record(i)
        if (student.user_name==user_name and student.password==password):
            profile(student)
def profile(student):
    while (True):
        show_student(student)
        print(" 1. exit")
        request=input("Enter a number:")
        if (request=="1"):
            break
main_app()