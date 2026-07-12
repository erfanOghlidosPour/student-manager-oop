#In the name of God 
import json
import os
#student_1.json for list of lists
#student_1_2.json for list of ditonaries
FILE_NAME_list="student_oop_list.json"
FILE_NAME_dictionary="student_oop_dictioary.json"
students=[]
#student class that it save in json with list of list or list of dictionary
class Student:
    def __init__(self,user_name:str,password:str,name: str,age : int,score : float):
        self.user_name=user_name
        self.password=password
        self.name=name
        self.age=age
        self._score=score
#for reading file and making record
    def __intit__(self , student,type):
        if (type=="list"):
            self.user_name=student[0]
            self.password=student[1]
            self.name=student[2]
            self.age=student[3]
            self.score=student[4]
        elif (type=="dictionary"):
            self.user_name=student["user_name"]
            self.password=student["password"]
            self.name=student["name"]
            self.age=student["age"]
            self.score=student["score"]
#for saving records in file
    def change_to_list(self):
        return [self.user_name,self.password,self.name,self.age,self.score]
    def change_to_dictionary(self):
        return {"user_name":self.user_name
                ,"password":self.password
                ,"name":self.name
                ,"age":self.age
                ,"score":self.score}
    @property
    def score(self):
        return self._score
    @score.setter
    def score(self,value):
        if type(value)==int or type(value)==float:
            if (value>=0 and value<=20):
                self._score=value
#add a student if it have unique user name
def add_student(user_name,password,name,age,score):
    global students
    if not(is_exist_student(user_name)):
        students.append(Student(user_name,password,name,age,score))
#show one student 
def show_student(student):
    print ("name = "+ student.name +", age = "+ student.age + ", score = " + student.score
           +", user_name = "+student.user_name+", password = "+student.password)
#show all students
def show_all_students():
    for i,student in enumerate (students):
        print(str(i+1)+" : ")
        show_student(student)
#get index (number of student in list)
def get_index():
    if (len(students)==0):
        return 0
    condition=True
    index=""
    while (condition):
        condition=False
        index=input("Enter index of book 1-"+str(len(students))+":")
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
        if (index>len(students) or index<1):
            condition = True
    return index-1
#delet student in list
def remove_student(index):
    global students
    if (type(index)!= int):
        return 0
    if (index<0 or index >= len(students)):
        return 0
    students=students[0:index]+students[index+1:len(students)]
#this method say that the user name is exist or not
def is_exist_student(user_name):
    for student in students:
        if (student.user_name==user_name):
            return True
    return False
#web for login
def login_web():
    login(input ("Enter the user name:")
    ,input ("Enter password:"))
def login(user_name,password):
    for student in students:
        if (student.user_name==user_name and student.password==password):
            profile(student)
#web for students work
def profile(student):
    while (True):
        show_student(student)
        print(" 1. exit")
        request=input("Enter a number:")
        if (request=="1"):
            break
#====methods for save file
#save list of lists in json
def write_json_file_of_lists():
    global students
    students_list=[]
    for student in students:
        students_list.append(student.change_to_list())
    write_file(students_list)
#save list of dictionaries in json
def write_json_file_of_dictionries():
    students_list=[]
    for student in students:
        students_list.append(student.change_to_dictionary())
    write_file(students_list)
#write value in json (type value is not important)
def write_file(values,file_name):
    with open (file_name,"w",encoding="utf-8") as file:
        json.dump(values,file,indent=4)
#====methods for read file
#change list of lists that save in file to list of students
def read_lists_of_records():
    list_of_students=[]
    file = read_file(FILE_NAME_list)
    for student in file:
        list_of_students.append(Student(student[0],student[1],student[2],student[3],student[4]))
    return list_of_students
#change list of dictionaries that save in file to list of students
def read_dictionaries_of_records():
    list_of_students=[]
    file = read_file(FILE_NAME_dictionary)
    for student in file:
        list_of_students.append(Student(student["user_name"]
                                        ,student["password"],student["name"]
                                        ,student["age"],student["score"]))
    return list_of_students
#read what in the file (type information in file is not important)
def read_file(file_name):
    with open(file_name,"r",encoding= "utf-8") as file:
        return json.load(file)