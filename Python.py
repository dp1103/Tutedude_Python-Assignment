# # 1. Grade Checker
# score=int(input("Enter the score: "))
# if score>=90:
#     print('A')
# elif score>=80 and score<=89:
#     print('B')
# elif score>=70 and score<=79:
#     print('C')
# elif score>=60 and score<=69:
#     print('D')
# elif score<60:
#     print('F')
# else:
#     print("Enter valid input")


# # 2. student grades
# student_grades={}
# while True:
#     print('Choose the option:')
#     print('1.Add a new student and grade')
#     print('2.Update an existing student’s grade.')
#     print('3.Print all student grades.')
#     print('4.Exit')
#     c=int(input('Enter your choice: '))
#     if c==1:
#         name = input("Enter student name: ")
#         grade=input("Enter grade: ")
#         student_grades[name] = grade
#         print(f"Added {name} with grade {grade}")
#     elif c==2:
#         name = input("Enter student name to update: ")
#         grade=input("Enter grade: ")
#         student_grades[name] = grade
#         print(f"updated {name} with grade {grade}")
#     elif c==3:
#         # print(student_grades)
#         for name, grade in student_grades.items():
#             print(f"{name}: {grade}")
#     elif c==4:
#         print('Exit')
#         break

# # 3. Write to a File
# f=open('demo.txt','w')
# f.write("\nHello , I am Darshan")
# print("written successful")
# f.close()

# # 4. Read from a file
# f=open('demo.txt','r')
# content = f.read()
# print("File content:")
# print(content)
# f.close()

