# Constructor
# it is special  method
# which run every time to create object

class calculator:
    def __init__(self,id1,mnf1_date,mrp1):
        self.id=id1
        self.mnf_date=mnf1_date
        self.mrp=mrp1
        print("an object is created")
    def add(s1, a, b):
        print(a + b)
        print(s1.id)

    def describe(self):
        print(self.id,self.mnf_date,self.mrp)

#id,manf_date,mrp

clc1=calculator(1,"2-sep",3)
clc2=calculator(5,"3-mar",3)

clc1.describe()
clc2.describe()


# print(clc1.id)
# print(clc2.id)
# clc3=calculator()
# clc4=calculator()

# clc1.add(2,3)
# clc2.add(4,5)
#clc3.add(9,11)

#Types of variables
# instance variable
# static/class variable
#
#Types of Methods
#instance method
#static method
#class method



#Instance Variable=>Those variable whose value is dependent on an instance.
#static / class variable=> These variables value not depends on instance it value is common to all the objects of that class

class calucator:
    company_name= "casio"

#                             class(static variable)

#          object1      object2               object3        object4


