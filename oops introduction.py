#OOPS
#why we use oops
#it is object orirented 
#In procedular language some disadvantages

# code maintainability
# Data Security, code exposure
# code reuse


#class and object

#object-real word entity
#behaviour and Data
#using methods we crate in behaviour
#using data we can create a variables

#types of variable: instance variable, ststic/class  variable
#types of methods: instance method, class merthod, static  method.

#self represents the current instance of the class.

#It is like a reference to the object that is calling the method.

#When you create multiple objects from the same class, self helps each object keep track of its own data.
 
class Claculator:
    def add(self, a, b):
        print(a + b)

    def sub(self, a, b):
        print(a - b)
    
    def mul(self, a, b):
        print(a * b)

    def describe(self):
        print(self.id, self.manf_date)

clc1=Claculator()
clc2=Claculator()
clc3=Claculator()
clc4=Claculator()
 
clc1.add(2, 3)
clc2.add(4, 5)
clc3.mul(5, 6)

#adding variables - 2 ways 1.manual way ,2. costructure
clc1.id=45

clc1.manf_date="01-sept"

clc2.manf_date="02-sept"
print(clc1.id)
print(clc1.manf_date)
print(clc2.manf_date)
clc1.describe()
clc2.describe()