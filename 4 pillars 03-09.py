# 4 pillars
#A P I E

# Inheritance

#Why inheritance

#Types of inheritance
#single inheritance
#multilevel inheritance (grandfather,father,child)
#multiple inheritance (b class,c class inheritance A class)
#hierarichal (single parent => multiple child class)

#single
class A:
    pass
class B(A):
    pass

#multi level inheritance
class A:
    pass
class B(A):
    pass
class c(B):
    pass

#multiple level inheritance
class A:
    pass
class B(A):
    pass
class c(B, A): #or (A,B)
    pass

#hirarical inheritance
class A:
    pass
class B(A):
    pass
class c(A): 
    pass

#hybride inheritance
class A:
    pass
class B(A):
    pass
class D:
    pass
class c(B, D): 
    pass

class Vehicle:
    def __init__(self,vehicle_id,vehicle_mode):
        print("vehicle construct called")
    company_name="Tata"
    def drive(self):
        print("vehicle in drive mode")
class car(Vehicle):
    def __init__(self):
        print("vehicles construct called")
    def drive(self):
        super().drive()
        print("car in drive")


cl=car()
# cl.drive()

#method reserlution order
#check the MRO=> print(liger.mro())

