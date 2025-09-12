#Abstract method
#Abstract class==> you cannot create an object for abstract class
# in abstract class atleast one abstrcat method
#if any abstrct class that inhertie from another abstrta classthat must be implement thier parent abstract method into child
# here P.ATM to C.SBI_ATM

from abc import ABC, abstractmethod


class AbstractExamples (ABC):

    #this method has no implemention means we cannot create objects
    @abstractmethod
    def show_details(self):
        pass

    # this method has implementaion
    def example_check(self):
        print("this is an example")
    
# abc1 = AbstractExamples()
# File "c:\Users\nemal\Desktop\opps\abstract.py", line 20, in <module>
#     abc1 = AbstractExamples()
# TypeError: Can't instantiate abstract class AbstractExamples without an implementation
# for abstract method 'show_details'

#here we must and should can herita the methods from main to other classes
#incase we can't do that it must behave like the @abstractmethod finally it raise an error because @abstr-- not implement any object.
class ATM (ABC):

    #this method has no implemention means we cannot create objects
    @abstractmethod
    def show_details(self):
        pass

    # this method has implementaion
    def example_check(self):
        print("this is an example")

class SBI_ATM (ATM):
    def show_details(self):
        print("SBI implentation details")

class  ICICI_ATM(ATM):
    def show_details(self):
        print("ICICI implentation details")


sb1=SBI_ATM()    
    