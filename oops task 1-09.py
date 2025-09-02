class calculator:
    def add(self, a, b):
        print(a+b)

    def sub(self, a, b):
        print(a-b)

    def mul(self, a, b):
        print(a*b)
        
    def div(self, a, b):
        # print(a/b)
        if b!=0:
            print(a/b)
            print("division possible")
        else:
            print("not division possible")

    def fdiv(self, a, b):
        #print(a//b)
        if b!=0:
            print(a//b)
            print("division possible")
        else:
            print("not division possible")

    def mod(self, a, b):
        #print(a%b)
        if b!=0:
            print(a%b)
            print("division possible")
        else:
            print("not division possible")
clc1=calculator()
clc2=calculator()

clc1.add(5,2)
clc2.add(7,4)

clc1.sub(5,2)
clc2.sub(7,4)

clc1.mul(5,2)
clc2.mul(7,4)

clc1.div(5,0)
clc2.div(7,4)

clc1.fdiv(5,2)
clc2.fdiv(7,4)

clc1.mod(5,2)
clc2.mod(7,4)