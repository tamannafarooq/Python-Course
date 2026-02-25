# list and tuples.
marks1=96.5
marks2=3.14
marks3=11.8
 
marks=[96.5,3.14,11.8]
print(marks)
print(type(marks))

print (marks[0])
print (marks[1:3])



# tuples:immutable 

tup=(96.5,3.14,11.8)
print(tup)
print(type(tup))
print (tup[0])

print(tup.index(3.14)) #to find the index of an element in a tuple

# write a program to ask the user to enter names of their 3 favourite movies and store them in list

mov1=input("enter 1st movie: ")

mov2=input("enter 2nd movie: ")

mov3=input("enter 3rd movie: ")

movies=[mov1,mov2,mov3]
print(movies)

# write a program to count the no of students with the "A" grade in the following tuple:
["C","D","A","A","B","B","A"]

grade=("C","D","A","A","B","B","A")

print(grade.count("A"))


grade=["C","D","A","A","B","B","A"]
grade.sort()
print(grade)





