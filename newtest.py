# class addition :
#     def getData(self):

#         self.x = int(input("enter the value of x"))
#         self.y = int(input("enter the value of y"))

#         def addData(self):
#             self.z = self.x + self.y

#     def showData(self):
          
#         print("value of x is :",self.x)
        
#         print("value of y is :",self.y)
        
#         print("value of z is :",self.z)

# d = addition()
# p = int(input("enter the value of p "))
# q = int(input("enter the value of q "))
# d.getData(p,q)
# d.addData()
# d.showData()

#memory management 
class Employee:
    eno,enm = None , None 
    def __init__(self):
        self.eno = 1 
        self.enm = "soni"
    def getDetails(self , eno , enm):
        self.eno = eno
        self.enm = enm
    def showDetails(self):
        print("Id is :",self.eno)
        print("Name is :",self.enm)

obj1 = Employee 

obj1.showDetails()


obj1.getDetails(101,"MAHI")
obj1.showDetails()