# #encapsulation : wrapping of all datamembers in a single unit is knowm as encapsualation to achieve at a time devolopment level 
# # its an object oriented fraturas which signify wrapping of data and fuctionality into a single unit is termed as 'encapsulation ',as it binds data inunit also consodered as 'data binding '
# #note : object will implement encapsulation 
# #->public member :a , method(),->private member :__a, __data()

# class employee :
#     __eno,__enm  = None , None 

#     def getEno(self):
#         return self.__enm 
#     def getEnm(self):
#         return self.___enm 
#     def setEno(self,eno):
#         self.__eno = eno 
#     def setEnm(self,enm):
#         self.__enm = enm 
#     def getDetails(self,eno,enm):
#         self.__eno = eno 
#         self.__enm = enm

#     def showDetails(self):
#         print("Id is :",self.__eno)
#         print("Name is :",self.__enm)

# obj1 = employee()
# obj1.getDetails(101,"harsh")
# obj1.showDetails()

# obj1.setEno(500)
# obj1.setEnm("miki")
# obj1.showDetails()

class A:
    def hello(self):
        print("A class Hello invoked :")
class B(A):
    def wish(self):
        print("B class wish invoked:")

obj = B()
obj.wish()
obj.hello()

ob = A()
ob.hello()
ob.wish()



class A :
    def 
