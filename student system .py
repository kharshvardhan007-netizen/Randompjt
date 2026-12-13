#student profile system 

#student_name = "harsh "
#age = 17 
#college = "sait"
#practice_hours = 2.3
##course_completed = False

#print("student name :", student_name)
#print("age :", age)
#print("college :", college)
#print("practice_hours:", practice_hours)
#if course_completed == True:
#   print("course completed")
#else:
#   print("course not completed")

#practice_hours= 10 - practice_hours
#print("remaining_hours:",practice_hours)

#if practice_hours >= 2.3:
  # print("student is eligible for certificate")
#else:
  # print("student is not eligible for certificate")

#student_name = "harshu"
#marks = 65 

#passed = marks >= 45

#print(passed)

#name = input("enter student name:")
#marks = int(input("enter marks:"))

#total = 100 
#percentage = (marks / total)*100
#passed = marks >= 99

#print("student name:", name)
#print("marks:",marks)
#print("percentage:",percentage)
#print("passed:",passed)

#students = ["harsh","abhi","harshu","alok","gourav"]
#print(students)
#print(students[0])
#students.append("arpit")
#students.remove("harsh")
#print(len(students))

#subject = ("maths","ai","english")
#print(subject)
#print(subject[0])
#print(len(subject))
# subject.append("social science")  # This will cause an error since tuples are immutable

#student ={"arsh","harsh","vansh","kansh","ansh","harsh"}
#student.add("harshu")
#student.remove("arsh")
#print(len(student))

#set1 = {"harsh","vansh","lucifer"}
#set2 = {"harsh","vansh","lucifer","harshu"}

#print( set1.intersection(set2))

#student = {
 # "name":"harshu",
 # "age": 17,
 # "marks":77
#}

#print(student["name"])
#print(student["marks"])
#print(student["age"])
#student.update({"marks":99})
#print(student["marks"])

#student.update({"college":"sait"})
#print(student["college"])

#del student["age"]
#print(student)

#print(student.keys())
#print(student.values())
#print(len(student))

#student = {
  #  "harsh":80,
  #  "riya":70,
  #  "ansh":00,
#}
#print(student["harsh"])
#student.update({"riya":99,})
#print(student["riya"])

students = {
    "joshi":77,
    "harsh":99,
    "yash":00,
}

print(students)
print(students["harsh"])
students.update({"rahul":99,})
print(students)
print(len(students))


students = {
    "aarush":80,
    "aman":70,
    "guru":60,
}
for name , marks  in students.items():
    print(name,"scored",marks , "marks")

if marks >= 75:
    print(name,marks)
else:
    print(name,"failed")