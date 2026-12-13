# # class Addition :
# #   x,y,z = 0,0,0
# # def getData(self,a,b):
# #     self.x = a
# #     self.y = b

# # def addata(self):
# #    self.z =self.x + self.y

# # class Demo :
# #     x = 0 
# #     def getData(self):
# #         self.x = 10 

# # d = Demo()
# # print(d.x)

# class Demo :
#     x = 0 
#     def getX(self):
#         return self.x



#     def setX(self,X):
#         self.X = X





# d = Demo()
# d.setX(10)
# print("value of x is :",d.getX())




# class Demo:
#     x = 0 
#     y = 0 
#     z = 0 

#     def getX(self):
#         return self.X

#     def getY(self):
#         return self.y 

#     def getZ(self):
#         return self.z

    
#         def addData(self):
#             self.Z = self.X + self . y
# d = Demo()
# d.getX(10)
# d.getY(10)
# d.addData()
# print("value of x is: ",d.getX())
# print("value of Y is: ",d.getY())
# print("value of Z is: ",d.getZ())




# class Add :
    # def setAdd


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

obj1 = Employee(101 , "miki ")

obj1.showDetails()

obj1.getDetails(101,"mahi")
obj1.showDetails()

class Employee:
    eno , enm = None , None 
    def __init__(self,id,name):
        self.eno = eno 
        self.enm = enm 
    def getDetails(self):
        self.eno = eno 
        self.enm = enm 
    def showDetails(self):
        print("Id is :",self.eno)
        print("Name is :",self.enm)

obj = Employee()
obj.geteDetails(201,"chintu")
obj.showDetails()

obj.eno=500
obj.eno= "miki"
obj1.showDetails()