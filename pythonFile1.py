# Understanding the concepts of class 

class myInformation:
    def __init__(self,fname,lname,age,occupation):
        self.fname = fname
        self.lname = lname
        self.age = age
        self.occupation = occupation
    def printInfo(self):
        print(f"First Name: {self.fname}")
        print(f"Last Name: {self.lname}")
        print(f"Age: {self.age}")

    def __str__(self):
        return f"{self.fname} {self.lname} is {self.age} years old"

#  creating objects from different instanced of the classes 

sunny_info = myInformation("Funny","Sharma",25)

class officialInfo(myInformation):
    def __init__(self,fname,lname,age,official_name,official_designation):
        super().__init__(fname,lname,age)
        self.official_name = official_name
        self.official_designation = official_designation

    def printInfo(self):
        print(f"Official Name: {self.official_name}")
        print(f"Official Designation: {self.official_designation}")

sunnyCompleteInfo = officialInfo("Sunny","Gautam",23,"Akshay Kumar","Software Engineer")

sunnyCompleteInfo.printInfo()
