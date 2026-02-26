name=str(input("what is your Name:"))
print("My Name is",name)

text="i am an engineering student"
rint(text[0:5]#slicing
      
text = "i am a Coder"
print(text.endswith("and ill be a good one"))

statement= "i am a student"
print(statement.capitalize())

wap to input users first name and print its length
name=str(input("what is your name"))
print(len(name))

write a program to find the occurence of 's' in a String.

name=str(input("write your name in only capital letters: "))
print(name.count("S"))

conditional statements.wap to check if a number entered by user is odd or even
a=int(input("enter a number: "))  
if a%2==0:
    print("the number is even")
else:  
    print("the number is odd")

wap to find the greatest of 3 numbers entered by the user 
a=int(input("enter first number: "))
b=int(input("enter second number: "))
c=int(input("enter third number: "))
if a>b and a>c:
    print("the greatest number is", a)
elif b>a and b>c:
    print("the greatest number is", b)
else:
    print("the greatest number is", c)

wap to check if a number is a multiple of 7 or not
a=int(input("enter a number:"))
if a%7==0:
    print("the number is divisible by 7")
else:
    print("the  number is not divisible by 7")