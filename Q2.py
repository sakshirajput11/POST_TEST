class person():
    def walk(self):
        print("person is walking")

    def talk(self):
        print("person is talking")

class teacher(person):
    def teach(self):
        print("teacher is teaching")

class student(person):
    def study(self):
        print("Student is studing")
    
t = teacher()
t.walk()
t.talk()
t.teach() 

s = student()
s.walk 
s.talk() 
s.study()