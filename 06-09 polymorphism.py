#polymorphism: method overloading,mtehod overriding, operator loding
# method overloading =>  differnt classes has same name with different parameters (in python methodoverloading is not but oops has MOL)
class add:
    def add (a, b):
        return a + b
    def add (a, b, c):
        return a + b + c

#method overriding=> parenrt class and child class has same method.

class human:
    def talk(self):
        print("human is talking")
class student(human):
    def talk(self):
        print("syudent is talking with his knowledge")
#why is it include polymorphism.
# ob1.talk()

#operator overloading

2 + 3
"2" + "3"
[1,2] + [3,4,5]

# &

#Duck typing
