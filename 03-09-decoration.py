#Decorators add additional functionality to Existing functions

#Add this three lines for printer but we don't edit this
#that you we are using decorators

#check requriments like paper,link
#printing in progress
#thank you

# def printer():
#     print("printing in progress")
# printer()

#decorators aslo function it will start with def keyword.

def example_decorator(func):
    def wrapper():
        print("check requriments like paper,link")
        func()
        print("Thank you")
    return wrapper

#here printeris parameters of example_decorator function
# link of function printer
@example_decorator
def printer():
    print("printing in progress")
printer()


@example_decorator
def fax():
    print("fax in progress")
fax() 


#@csrf is used to check the details is valid details are not (SQL Injection).

@example_decorator
def login():
    print("checking login details")
login()