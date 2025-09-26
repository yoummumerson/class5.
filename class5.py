"""Write a Python program that takes a name as an input from the user and then creates a function
 that accepts the same name as a parameter and greets the user.
def greeting(name):
    print("Good morning",name)
greeting("reyaansh")
Write a Python program that will take a number as an
 input from the user and then creates a function that accepts the same number as a parameter and returns
 its absolute value. (Example - a negative
 number is converted to a positive numbe
 r, the positive number remains the same).
def absolute_value(num):
    if num>=0:
        return num
    else:
        return -num
print("Absolute value of 25 :", absolute_value(25))
print("Absolute value of -25 :", absolute_value(-25))


 Write a Python program that takes any word as an input from the user and then creates a function that accepts the same word as a parameter and checks whether it is a palindrome or not. (Palindrome word is the same when read
  in both directions - forward or backward. Example - racecar)
name="understandable"
print(name[::-1])"""
name=input("enter the word-")
if name==name[::-1]:
    print("Its a palindrone")
else: 
    print("Its not a palindrone")


    
