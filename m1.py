# fact = ["rain"]

# rules = {
#     "rain":"carry umbralla "
# }
# if "rain"in fact :
#     print("canclusion",rules["rain"])
class Demo:  #demo class name 
    def hello(self):     #hello is a function naem and self is a keyword 
        print("hello world ")

obj = Demo()
#hello()#error : hello name is not define 
obj.hello()#here calling :. is responsible for calling


print("information about class Demo")
print("Doc string :",Demo.__doc__)
print("class name :",Demo.__name__)
print("base class :",Demo.__base__)
print("module name:",Demo.__module__)
print("info.dictioinary :",Demo.__dict__)


#print("information about class int")
#print("Doc string :",int._doc_)
#print("class name :",int._name_)
#print("module name:",int._module_)
#print("info.dictioinary :",Demo._dict_)




