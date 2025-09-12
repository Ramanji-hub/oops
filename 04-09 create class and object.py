# Question:
# Create a class called Car with the following attributes:

# brand (e.g., "Toyota")

# model (e.g., "Corolla")

# year (e.g., 2022)

# Add a method called display_info() that prints the details of the car.

# Now, create an object of the class with your own values and call the display_info() method to show the car details.

class car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
    def display_info(self):
        print("brand",self.brand,"model",self.model, "year" ,self.year )
a= car ("Toyota", "corolla","2022")
b= car("Toyota", "corolla","2025")
a.display_info()
b.display_info()
    


