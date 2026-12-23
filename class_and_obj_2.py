

class students():

    def getdetails(self):
        self.name = input("Enter student name : ")
        self.roll = int(input("Enter the roll number :"))
        self.tam = int(input("Enter the tamil mark :"))
        self.eng = int(input("Enter the enlish mark :"))
        self.mat = int(input("Enter the maths mark :"))
        self.sci = int(input("Enter the science mark :"))
        self.soc = int(input("Enter the social mark :"))

    def displaydetails(self):
        print("Name : ",self.name)
        print("Roll no : ",self.roll)
        print("Average mark : ",((self.tam+self.eng+self.mat+self.sci+self.soc)/5))

s1=students()
s1.getdetails()
s1.displaydetails()
              
              
0
