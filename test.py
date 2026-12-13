# # # # # x = "hello world"
# # # # # print(x)
# # # # # name = "harsh vardhan"
# # # # # age = 17
# # # # # collage = "sait"
# # # # # print(name)
# # # # # print(age)
# # # # # print(collage)

# # # # # student = ("harsh" , 17)
# # # # # print(student)

# # # # # print("*")
# # # # # print("**")
# # # # # print("***")
# # # # # print('she said , "hello world! "')

# # # # # x = ("harsh" , 17 , 18.0 , False )
# # # # # print(x)

# # # # # a = 10 
# # # # # b = 20 
# # # # # a, b = b, a 
# # # # # print("a =",a)
# # # # # print("b=",b)

# # # # # #take a number as input and print its type before it to int 
# # # # # x = input("Enter a number: ")

# # # # # print(type(x))

# # # # # num = input ("enter a number:")

# # # # # print("before conversion:",type(num))

# # # # # num = int(num)
# # # # # print("after conversion:",type(num))

# # # # name = "harsh vardhan"
# # # # age = 17
# # # # height = 66.9
# # # # is_student = True

# # # # print(age)
# # # # print(name)
# # # # print(height)
# # # # print(is_student)

# # # # # Store two numbers in variables and print both.

# # # # x = (9)
# # # # y = (8)

# # # # print(x)
# # # # print(y)


# # # #why not name = int(input("enter your name:"))  because name is string and int is integer so it will give error
# # # name = input("enter your name:")
# # # print(name)
# # # age = input("enter your age:")
# # # print(age)
# # # height = input("enter your height:")
# # # print(height)
# # # #print("type of name is:")
# # # print(type(name))
# # # #print("type of age is:")
# # # print(type(age))
# # # #print("type of height is:")
# # # print(type(height))

# # name = input("enter student name :")

# # sub1 = int(input("enter subject 1 marks:"))
# # sub2 = int(input("enter subject 2 marks:"))
# # sub3 = int(input("enter subject 3 marks:"))

# # #calculate total marks 
# # total = sub1 + sub2 + sub3 

# # #calculate percentage 
# # percentage = (total/300)*100
# # print("subject:",name)
# # print("total marks:",total)
# # print("percentage:",percentage)

# # #check pass or fail 
# # if sub1 < 33 or sub2 < 33 or sub3 < 33:
# #     print("result:fail")
# # else:
# #     print("result:pass")

# # #calculate grade 
# # if percentage < 0 or percentage >100 :
# #    print("invalid")
# # elif percentage -1 or -100:
# #     print("invalid")
# # elif percentage >=90:
# #     print("grade:A")
# # elif percentage >=75:
# #     print("grade:B")
# # elif percentage >= 60:
# #     print("grade c")
# # elif percentage >=33:
# #     print("grade D")
# # else:
# #     print("grade : F")

user = input("enter the user name :")
# #unit = int(input("enter  units consumed:"))
    print("user name:",user )
# #print("units consumed:", unit )
unit = 280
remaining = unit - 100 
remaining = remaining - 100 
    print(remaining)

if unit <= 100:
    bill = unit*2