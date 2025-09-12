from abc import ABC
class person(ABC):
    def __init__(self, name, age):
        self.name=name
        self.age=age
        print("person constructor called")

    @abstractmethod
    def print_role(self):
        pass

class student(person):
    def __init__(self, student_id,name,age):
        super().__init__(name,age)
        self.student_id=student_id
        self.sd_course_list=[]
    def print_role(self):
        return "student"
    def enroll_to_course(self,course_name):
        self.sd_course_list.append(course_name)
    def show_enrolled_courses(self):
        print(self.sd_course_list)

    def __str__(self):
        return str(self.student_id)
std1=student(1,"mahesh",25)
print(std1)
class Teacher(person):
    def __init__(self,teacher_id,name,age):
        super().__init__(name,age)
        self.teacher_id=teacher_id
        self.teacher_course_list=[]
    def print_role(self):
        return "Teacher"
    def enroll_to_course(self,course_name):
        self.teacher_course_list.append(course_name)
    def show_enrolled_courses(self):
        print(self.teacher_course_list)
    
    def __str__(self):
        return str(self.teacher_id)
teach1=Teacher(2,"yuma",26)
print(teach1)
print(teach1.teacher_id)
std1.show_enrolled_courses()
std1.enroll_to_course("DBMS")
std1.enroll_to_course("oops")
std1.show_enrolled_courses()

class course:
    def __init__(self,course_name,course_code,teacher=None,):
        self.course_name=course_name
        self.course_code=course_code
        self.teacher=teacher
        self.students=[]
    
    def set_teacher(self, teacher):
        self.teacher=teacher
    def enroll_student(self, student):
        self.students.append(student)