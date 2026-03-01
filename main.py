# Write a program to create a class with name Student and perform the following tasks 
# - Create a class variable grade and name 
# - Create a function to print a sentence 
# - Create a function to print class variables grade and name 
# - Create an object of class Student Call the two functions to
class Student:
    def __init__(self,grade,name):
        self.grade=grade
        self.name=name
    def display(self):
        print(self.grade)
        print(self.name)
s=Student("90%","Sophia")
s.display()