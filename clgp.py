# # # # # # list_data = []
# # # # # # print(list_data)
# # # # # # print(type(list_data))
# # # # # # #fetch the data from list : manually type 
# # # # # # print(list_data[0])




# # # # # # list_data = [ 10 , 20 , 30 , 40 ,50 ]
# # # # # # for i in range (len(list_data)):
# # # # # #     #print(i)
# # # # # #     print(list_data[i], end= " " )
# # # # # # print


# # # # # # size = int (input("enter total no of element store in list"))
# # # # # # #INPUT
# # # # # # for i in range (0 , size):
# # # # # #     ele = input("enter list element :")

# # # # # # #fetch dat afrom list one by one using for loop 
# # # # # # print("list element is :")
# # # # # # for i in range (len(list_data)):
# # # # # #     print(list_data[i])

# # # # # # #sum of element from given list 
# # # # # # list_data = []
# # # # # # sum = 0 
# # # # # # size = int(input("enter total no of element store in list "))

# # # # # # #input
# # # # # # for i in range (0, size):
# # # # # #     ele = int(input("enter list element :"))
# # # # # #     list_data.append(ele)

# # # # # # #fetch data from list one by one using loop 
# # # # # # print("list element is :")
# # # # # # for i in range (len(list_data)):
# # # # # #     print(list_data[i],end = "")
# # # # # #     sum = sum + list_data(i)

# # # # # # print("\nsum of the list element is :",sum)

# # # # # #find the maximmum element from the give list 
# # # # # list_data = [ 10 , 29 ,88 ,99 , 75 ]

# # # # # max = list_data[0]
# # # # # print("list element is :")
# # # # # for i in range (len(list_data)):
# # # # #     print(list_data[i],end= "")
# # # # #     if(max < list_data[i]):
# # # # #         max = list_data[i]
# # # # # print ("\nmaximum list element is : ", max)


# # # # # list_data = [ 19 , 33 , 55 ,84 ,98 ]
# # # # # print("actual list element is :")
# # # # # for i in range (len(list_data)):
# # # # #     print(list_data[i],end = "")

# # # # # for i in range (len(list_data)):
# # # # #     for j in range (i+l , len(list_data)):
# # # # #         if (list_data)


# # # # #print given data list element is sorted or not 
# # # # #list_data = [10 , 50 , 40 ,30 , 20 ]
# # # # # list_data = [10, 20 ,10 ,30 ,20 ]
# # # # # print("actual list element is :")
# # # # # for i in range (len(list_data)):
# # # # #     print(list_data[i], end = "")

# # # # # sorted = False ;
# # # # # for i in range (len(list_data)-1):
# # # # #     if (list_data[i]>list_data[i+1]):
# # # # #         sorted = True 
# # # # #         break

# # # # # if (sorted == False):
# # # # #     print("\n Given list elment is sorted ")
# # # # # else:
# # # # #     print("\n given list element is unsorted :")

# # # # # list_data = [ 10, 20 ,10,20,10]
# # # # # print("actual list element is :")
# # # # # for i in range (len(list_data)):
# # # # #     print(list_data[i], end = " ")

# # # # # ele_count = 0 
# # # # # count = 0 

# # # # # for i in range (len(list_data)-1):
# # # # #     visited = 0 
# # # # #     for k in range (i):
# # # # #         if (list_data[i]== list_data[k]):
# # # # #             visited = 1;
# # # # #             break 
# # # # #         if visited :
# # # # #             continue 
# # # # #     count = 0 
# # # # #     for j in range (len(list_data)):
# # # # #         if (list_data[i]==list_data[j]):
# # # # #             count+= 1 

# # # # #     if (count > ele_count):
# # # # #         ele_count = count
# # # # #         ele = list_data[i]

# # # # # print("maximum frequency element :", ele)
# # # # # print("occurs times :", ele_count)

# # # # # #insert a element at specifc position 

# # # # # list_data = [10 , 20 , 10 ,20 , 10 ]
# # # # # print(list_data)

# # # # # list_data[3] = 30 

# # # # # print(list_data)

# # # # # list_data = [10 , 20 , 10 , 20 , 10 ]
# # # # # print(list_data)

# # # # # index = int(input("enter indexing to change element on this postion  "))
# # # # # found = 0 
# # # # # for i in range (len(list_data)):
# # # # #     if(i == index):
# # # # #         ele = int(input("enter element to replace on this position "))
# # # # #         list_data[i] = ele 
# # # # #         found = 1 

# # # # # if (found == 0):
# # # # #    print("indexing not found :")
# # # # # else:
# # # # #     print("element succesfully replace ")

# # # # # print("after change list data element :")
# # # # # print(list_data)

# # # # # list_data = []
# # # # # tuple_data = ()

# # # # # print(type(list_data))
# # # # # print(type(tuple_data))

# # # # # tuple_data = (11, 22 , 33 ,44 ,55 )
# # # # # print(tuple_data)

# # # # # print(tuple_data[0],end = "")
# # # # # print(tuple_data[1],end = "")
# # # # # print(tuple_data[2],end = "")
# # # # # print(tuple_data[3],end = "")
# # # # # print(tuple_data[4],end = "")

# # # # # print(0)
# # # # # for  i in range (len(tuple_data)):
# # # # #     print(tuple_data[i])

# # # # # tuple_data =(11 , 22 , 33 ,44 , 55 )
# # # # # print(tuple_data)

# # # # # l_data = list(tuple_data)

# # # # # l_data[3] = 500 

# # # # # tuple_data = tuple(l_data)
# # # # # print(tuple_data)

# # # # #dictonary inside the dictionary  = it's know as nested dictionary 
# # # # emp_data = {"id ":101 , "name":"mahi", "sal":10000.500,
# # # #             "address":{
# # # #                 "street_no": 1,
# # # #                 "area": "MR-10",
# # # #                 "city" : "indore"            
# # # #             }}

# # # # # #access manally 
# # # # # for key in emp_data: 
# # # # #     print(type(key),"1",type(emp_data[key]))

# # # # # print("============================================")

# # # # # for key in emp_data:
# # # # #    if emp_data[key]==dict:
# # # # #        print("Hello....")
# # # # # else:
# # # # #     print("Bye....")
# # # # print("Id is ",emp_data["id"])
# # # # print("name is ", emp_data['name'])
# # # # print("salary is", emp_data['salary'])
# # # # print("address is", emp_data['address']["street_no"],end="")
# # # # print("address  is ",emp_data['address']["area"],end="")
# # # # print("address is ",emp_data[address]["city"])


# # # #list of dictionary
# # # # std = [{"id":101,"name":"mahi","sal":10000.500} ,
# # # #       {"id":102,"name":"harsh","sal":10000.500} ,
# # # #       {"id":103,"name":"rahul","sal":10000.500}]

# # # # print(len(std))

# # # # for i in range (len(std)):
# # # #    for key in std [i]:
# # # #     print(std[i][key],end= " :")
# # # #    print()        

# # # std1 = {"id":101,"name":"mahi","sal":10000.500} 
# # # std2 = {"id":102,"name":"harsh","sal":10000.500} 
# # # std3 = {"id":103,"name":"rahul","sal":10000.500}

# # # std = [std1 , std2 , std3]
# # # print(len(std))

# # # for i in range (len(std)):
# # #    for key in std[i]:
# # #      print(std[i][key],end= " : ")
# # #    print()


# # #without return value , withouut argument 
# # print("before fuction invoked : ")
# # def show ():
# #     print("show invoked :")

# # show ()
# # print("after fuction invoked : ")


# # def fact (): 
# #     num = int(input("enter any number :"))
# #     f = 1 
    


# def show (x):l
# print("value of x is : ",x)

# show(12)

# a = 100
# show(a)

# def fact(num):
#   f = 1 
#   for i in range (1,num+1):
#     f = f* i 
#   print("factorial is :",f)

# n = int(input("enter any number:"))
# fact(n)

# def check(num):
#  cout = 0 
# for i in range (1 ,num+1):
#      if ( num %i ==0):
#       cout += 1
# if(count == 2):
#   print("given number is prime :")
# else:
#   print("given number is not prime :")

# n = int(input("enter any number : "))
# check(n)

# def show(x):
#   print("value of x is :",x)
#   return "Hello"

# res = show(12)

# print("value of res :",res)

# def add ( x ,y ):
#   z = x+y 
#   return z ;

# a = 10
# b = 20 
# res =  add(a,b)
# print("add is : res")
# print("add is : add")

# def fact(num):
#   f = 1
#   for i in range( 1 , num+1):
#     f = f*1 
#   return f 

# n = int(input("enter any number :"))
# res = fact(n)
# print("factorial ")

# def chack(num):
#   count = 0 
#   for i in range(1,num+1):
# if(num % i == 0 ):
#   cout += 1
# if (count ==2):
#    return True
# else:
#   return False

# n = int(input("enter any number :"))
# res = check(n)
# if res = check(n)
#    print("given number is prime :")
# else:
#   print("given number is notprime")


# def show()
#   return"Hello"
# res = show()
# print("value of res :",res)

# def fact():
#   num = int(input("enter any number :"))
#   f = 1 
#   for i in range (1,num+1):



# print("before exception")
# x = int(input("enter  the value of x:"))
# y = int(input("enter the value of y :"))
# z = x/y

# print("value of x = ", x)
# print("value of y = ",y)
# print("add = ,z")

# print("after exception")


#if value of b = 0 , zerodivisionerror: division 

l=[10,20,30,40,50]
print("l(2):",[2])
print("l(6):",[6])

print("name:",['enm'])
print("name:",['eml'])

print("before function invoked:")


data = "10"
num = int(data)
print(num)

data = "TEN"
num = int(data)
print(num)

def demo(a,b):
    print("demo function invoked")

demo(11,22)
demo(10)

print("after funtion invoked:")

print("before function invoked :")
import random 
import m1 
print("module import successfully...")
print("after function invoked:")


