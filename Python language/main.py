# Escape Sequences
""" 
print(
  ("hey i am a \"good/bad\" boy \nand this viewre is \t tabbed")
  "Ahnaf \r" 
  "Ahnaf \a" 
  "Ahnaf \b" 
  "Ahnaf \f" 
  "Ahnaf \v" 
  "Ahnaf \0"  
  " Ahnaf\x1b " 
  " Ahnaf\x1c "
  " Ahnaf\x1d " 
  " Ahnaf\x1e " 
  " Ahnaf\x1f "
  )
"""

# Comments
# hey Ahnaf dont remove this line
""""Rapidly build modern websites without ever leaving your HTML.
edfkhuigfdnklngsfksfvkn"""

# Print Statement
"""
print("Hi", 5,56, sep="~", end="009\n")
print("ahnaf")
"""
# Variables
"""
a = complex(8, 2)
b = True
c = "Harry"
d = None
print(a)
print(b)
print(c)
print(d)
a1 = 9
print(a + a1)
"""
# Data Types
"""
a = complex(8, 2)
b = True
c = "Harry"
print("The type of a is ", type(a))
print("The type of b is ", type(b))
print("The type of c is ", type(c))
"""
# Sequenced data: list, tuple
"""
list1 = [8, 2.3, [-4, 5], ["apple", "banana"]]
print(list1)

tuple1 = (("parrot", "sparrow"), ("Lion", "Tiger"))
print(tuple1)

"""
# Mapped data: dict
"""
dict1 = {"name": "Sakshi", "age": 20, "canVote": True}
print(dict1)
"""

# Typecasting
"""
a = "4"
b = "6"
print( a+b )
print(int(a) + int(b))

string = "15"
number = 7
string_number = int(string) #throws an error if the string is not a valid integer
sum= number + string_number
print("The Sum of both the numbers is: ", sum)
"""

# Implicit TypeCasting
"""
c = 1.9
d = 8
print(c + d)

# Python automatically converts
# a to int
a = 7
print(type(a))

# Python automatically converts b to float
b = 3.0
print(type(b))

# Python automatically converts c to float as it is a float addition
c = a + b
print(c)
print(type(c))
"""

# User Input
"""
a = input( "Enter your name: ")
print("My name is", a)

x = input("Enter first number: ")
y = input("Enter second number: ")
print( x + y )
print(int(x) + int(y))
"""

# Strings
"""
name = "Ahanf"
friend = "Al"
anotherFriend = 'laiba'
print( "Hello, "+ name)

apple = 'He said,"I want to eat an apple'

Apple = '''He said, 
Hi Harry
hey I am good
"I want to eat an apple'''
print(apple)
print(Apple)
"""

# a = """Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua."""
# print(a)
"""
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
# print(name[5]) # Throws an error
print("Lets use a for loop\n")
for character in apple:
    print(character)
"""

# Strings Slicing and Operations on Strings
"""
fruit = "Mango"
mangoLen = len(fruit)
print(mangoLen)

print(fruit[0:4]) # including 0 but not 4
print(fruit[1:4]) # including 1 but not 4
print(fruit[:5])
print(fruit[0:-3])
print(fruit[:len(fruit)-3])
print(fruit[-1:len(fruit) - 3])
print(fruit[-3:-1])
"""

# Quick Quiz:
# nm = "Harry"
# print(nm[-4: -2])

# String Methods in Python
"""
# Strings are immutable

a = "!!!Ahnaf!! !!!!!!!!! Ahnaf"
print(len(a))
print(a)
print(a.upper())
print(a.lower())
print(a.rstrip("!"))
print(a.replace("Ahnaf", "John"))
print(a.split(" "))
blogHeading = "introduction tO jS"
print(blogHeading.capitalize())

str1 = "Welcome to the Console!!!"
print(len(str1))
print(len(str1.center(50)))
print(a.count("Ahnaf"))

str1 = "Welcome to the Console !!!"
print(str1.endswith("!!!"))

str1 = "Welcome to the Console !!!"
print(str1.endswith("to", 4, 10))

str1 = "He's name is Dan. He is an honest man."
print(str1.find("ishh"))
# print(str1.index("ishh"))

str1 = "WelcomeToTheConsole"
print(str1.isalnum())
str1 = "Welcome"
print(str1.isalpha())

str1 = "hello world"
print(str1.islower())

str1 = "We wish you a Merry Christmas\n"
print(str1.isprintable())

str1 = "         "       #using Spacebar
print(str1.isspace())
str2 = "  "       #using Tab
print(str2.isspace())

str1 = "World Health Organization" 
print(str1.istitle())

str2 = "To kill a Mocking bird"
print(str2.istitle())

str1 = "Python is a Interpreted Language" 
print(str1.startswith("Python"))

str1 = "Python is a Interpreted Language" 
print(str1.swapcase())

str1 = "His name is Dan. Dan is an honest man."
print(str1.title())
"""

# If Else Conditional Statements in Python
"""
a = int(input("Enter your age: "))
print("Your age is:", a)
# Conditional operators 
# >, <, >=, <=, ==, !=
# print(a>18)
# print(a<=18)
# print(a==18)
# print(a!=18)
if(a>18):
  print("You can drive")
  print("Yes")
else:
  print("You cannot drive")
  print("No")
  print("Yay!")

  
applePrice = 10
budget = 200
if (budget - applePrice > 50):
      print("Alexa, add 1 kg Apples to the cart.")
else:
      print("Alexa, do not add Apples to the cart.")

# elif Statements

num = int(input("Enter the value of num: "))
if (num < 0):
  print("Number is negative.")
elif (num == 0):
  print("Number is Zero.")
elif (num == 999):
  print("Number is Special.")
else:
  print("Number is positive.")

print("I am happy now")

# Nested if statements
num = 20
if (num < 0):
    print("Number is negative.")
elif (num > 0):
    if (num <= 10):
        print("Number is between 1-10")
    elif (num > 10 and num <= 20):
        print("Number is between 11-20")
    else:
        print("Number is greater than 20")
else:
    print("Number is zero")
"""

# Match Case Statements
"""
x = int(input("Enter the value of x: "))
# x is the variable to match
match x:
    # if x is 0
    case 0:
        print("x is zero")
    # case with if-condition
    case 4 if x % 2 == 0:
        print("case is 4")
    case _ if x!=90:
          print(x, "is not 90")
    case _ if x!=80:
          print(x, "is not 80")
    case _:
        print(x)
"""

# For Loops
"""
name = 'Ahnaf'
for i in name:
    print(i)
    if(i =="n"):
      print("This is something special!")

colors = ["Red", "Green", "Blue", "Yellow"]
for color in colors:
  print(color)
  for i in color:
    print(i)

for k in range(5):
  print(k + 1)
  
for k in range(1 , 20001):
  print(k)

for k in range(1, 12, 4):
  print(k)
"""

# While Loops
"""
i = 0
while(i<=3):
  print(i)
  i = i+1

i = int(input("Enter the number: "))
print(i)
while(i<=38):
  i = int(input("Enter the number: "))
  print(i)

print("Done with the loop")

count = 5
while (count > 0):
  print(count)
  count = count - 1
else:
  print("I am inside else")

  
while True:
  number = int(input("Enter a positive number: "))
  print(number)
  if not number > 0:
    break
"""

# break and continue
"""
for i in range(12):
  if(i == 10):
    print("Skip the iteration")
    continue
  print("5 X", i, "=", 5 * i)
for i in range(1,101,1):
    print(i ,end=" ")
    if(i==50):
        break
    else:
        print("Mississippi")
print("Thank you")

for i in [2,3,4,6,8,0]:
 if (i%2!=0):
    continue
 print(i)
i = 0
while True:
  print(i)
  i = i + 1
  if(i%100 == 0):
    break
"""

# Functions
"""
def calculateGmean(a, b):
  mean = (a * b) / (a + b)
  print(mean)


def isGreater(a, b):
  if (a > b):
    print("First number is greater")
  else:
    print("Second number is greater or equal")


def isLesser(a, b):
  pass


a = 8
b = 5
isGreater(a, b)
calculateGmean(a, b)
# gmean = (a*b)/(a+b)
# print(gmean)

c = 8
d = 74
isGreater(c, d)
calculateGmean(c, d)
# gmean2 = (c*d)/(c+d)
# print(gmean2)
"""

# Function Arguments
"""
# def average(a, b, c=1):
#   print("The average is ", (a + b + c) / 2)
# average(5,7)


def avarage(*numbers):
  for i in numbers:
    sum = 0
    sum = sum + i
    print("Avearge is: ", sum / len(numbers))

    return sum / len(numbers)
c = avarage (5, 6,7,1)
print(c)



def name(**name):
  # print(type(name))
  print("Hello,", name["fname"], name["mname"], name["lname"])


name(mname="Buchanan", lname="Barnes", fname="James")
"""

# Lists
"""
marks = [3, 5, 6, "Ahnaf", True, 6, 7 , 2, 32, 345, 23]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[4])
print(marks[5])


print(marks[-3]) # Negative index
print(marks[len(marks)-3]) # Positive index
print(marks[5-3]) # Positive index
print(marks[2]) # Positive index

if "55" in marks:
  print("yes")
else:
  print("no")

# Same thing applies for strings as well!
if "hn" in "Ahnaf" :
  print("yes")
else:
  print("no")

print(marks[0:7])
print(marks[1:9])
print(marks[1:9:3])

lst = [i*i for i in range(6)]
print(lst)
lst = [i*i for i in range(20) if i%2==0]
print(lst)
"""

# List Methods
"""
l = [25, 35, 3, 5, 6, 8, 10, 53, 35, 65, 36]
print(l)
l.append(11)
l.sort(reverse=True)
l.reverse()
print(l.index(35))
print(l.count(35))
print(l)
m = l.copy()
m[0] = 0
l.insert(1, 899)
m = [900, 1000, 1100]
k = l + m
print(k)
l.extend(m)
print(l)
"""

# Tuples
"""
tup = (1, 2, 76, 342, 32, "green", True,3756)
print(type(tup), tup)
print(len(tup))
print(tup[0])
print(tup[-1])
print(tup[2])

if 3756 in tup:
  print("yes is present in this tup")

tup2 = tup [1:5]
print(tup2)
"""

# Operations on Tuples
"""
countries = ("Spain", "Italy", "India", "England", "Germany")
temp = list(countries)
temp.append("Russia")       #add item 
temp.pop(3)                 #remove item
temp[2] = "Finland"         #change item
countries = tuple(temp)
print(countries)

countries = ("Pakistan", "Afghanistan", "Bangladesh", "ShriLanka")
countries2 = ("Vietnam", "India", "China")
southEastAsia = countries + countries2
print(southEastAsia)


tuple1 = (0, 1, 2, 3, 2, 3, 1, 3, 2)
res = tuple1.count(3)
print('Count of 3 in tuple1 is:', res)
res = tuple1.index(3)
res = tuple1.index(3, 4, 8)
res = len(tuple1)
print('First occurrence of 3 is', res)
"""

# f-strings
"""
letter = "Hey my name is {1} and I am from {0}"
country = "Bangladesh"
name = "Ahnaf"

print(letter.format(country, name))
print(f"Hey my name is {name} and I am from {country}")
print(f"We use f-strings like this: Hey my name is {{name}} and I am from {{country}}")
price = 49.09359
txt = f"For only {price:.2f} dollars!"
print(txt)

print((f"{2 * 30}"))
print(type(f"{2 * 30}"))
"""

# Docstrings
"""
def square(n):
    '''Takes in a number n, returns the square of n'''
    print(n**2)
square(5)
print(square.__doc__)
"""

# Recursion
"""
factorial(7) = 7*6*5*4*3*2*1
factorial(6) = 6*5*4*3*2*1
factorial(5) = 5*4*3*2*1
factorial(4) = 4*3*2*1
factorial(0) = 1


factorial(n) = n * factorial(n-1)
def factorial(n):
  if (n == 0 or n == 1):
    return 1
  else:
    return n * factorial(n - 1)


print(factorial(5))
5 * factorial(4)
5 * 4 * factorial(3)
5 * 4 * 3 * factorial(2)
5 * 4 * 3 * 2 * factorial(1)
5 * 4 * 3 * 2 * 1

Quick Quiz: Write a program to print the Fibonacci sequence
f(0) = 0
f(1) = 1
f(2) = f(1) + f(0)
f(n) = f(n-1) + f(n-2)
"""

# Sets
"""
s = {2,5,5,7}
print(s)

info = {"Carla", 19, False, 5.9, 19}
print(info)

Ahnaf = set()
print(type(Ahnaf))

for value in info:
  print(value)
"""

# Set Methods
"""
s = {1, 5, 35, 7}
s2 = {3, 5, 6, 2}
print(s.union(s2))
s.update(s2)
print(s.intersection(s2))
print(s.intersection_update(s2))
print(s.symmetric_difference(s2))
print(s.difference(s2))
print(s.difference_update(s2))
print(s,s2)
print(s.isdisjoint(s2))
print(s.issuperset(s2))
s3 = {"Seoul", "Madrid","Kabul"}
print(s.issuperset(s3))
print(s2.issubset(s))
s.add("Helsinki")
print(s)
s.update(s2)
print(s)
# s.remove("35")
# print(s)
s = {"Tokyo", "Madrid", "Berlin", "Delhi"}
item = s.pop()
print(s)
print(item)
# cities = {"Tokyo", "Madrid", "Berlin", "Delhi"}
# del cities
# print(cities)

s = {"Tokyo", "Madrid", "Berlin", "Delhi"}
s.clear()
print(s)

info = {"Carla", 19, False, 5.9}
if "Carla" in info:
    print("Carla is present.")
else:
    print("Carla is absent.")
"""

# Dictionaries
"""
dic = {
  "Ahnaf": "Human being",
  "Spoon": "object"
}
print(dic["Ahnaf"])

info = {'name':'Farib', 'age':19, 'eligible':True}
print(info)

print(info['name'])
print(info.get('eligible'))
print(info.keys())
print(info.values())

for key in info.keys():
  print(f"The value corresponding to the key {key} is {info[key]}")

print(info.items())
for key, value in  info.items():
   print(f"The value corresponding to the key {key} is {value}")
"""

# Dictionary Methods
"""
ep1 = {122: 45, 123: 89, 567: 69, 670: 69}
ep2 = {222: 67, 566: 90}

ep1.update(ep2)
ep1.clear()
empt =()
print(empt)
ep1.pop(122)
ep1.popitem()
del ep1 [122]
print(ep1)
"""

# else in Loop
"""
i = 0
while i<7:
  print(i)
  i = i + 1
  if i == 4:
    break
else:
  print("Sorry no i")


for x in range(5):
    print ("iteration no {} in for loop".format(x+1))
else:
    print ("else block in loop")
print ("Out of loop")
"""

# Exception Handling
"""
a =input("Enter the number:")
print(f"Multiplication table of {a} is: ")
try:
 for i in   range(1,11):
  print(f"{int(a)} x {i} = {int(a)*i}")
except Exception as e:
  print("Sorry some error occured")
  
print("Some imp lines of code")
print("End of program")

try:
  num = int(input("Enter an integer: "))
  a = [6, 3]
  print(a[num])
except ValueError:
  print("Number entered is not an integer.")

except IndexError:
 print("Index Error")
"""

# Finally Clause
"""
def fun1():
 try:
  l = [1, 5, 6, 7]
  i = int(input("Enter the index: "))
  print(l[i])
  return 1
 except:
  print("some error occured")
 finally: 
  print("I am always executed")

x = fun1()
print (x)
"""
# Raising Custom errors
"""
a = int(input("Enter any value between 5 and 9 :"))
if(a<5  or a>9):
  raise  ValueError("Value should be between 5 and 9")
"""

# If ... Else in One Line
"""
a = 330304
b = 3300
print("A") if a > b else print("=") if a == b else print("B")

c = 9 if a>b else 0
print(c)
"""

# Enumerate function
"""
marks = [12, 56, 32, 98, 12,  45, 1, 4]


for index, mark in enumerate(marks,start=1):
  print (mark)
  if (index == 3):
   print("Ahnaf awesome!")

# Loop over a list and print the index and value of each element
fruits = ['apple', 'banana', 'mango']
for index, fruit in enumerate(fruits):
    print(index, fruit)
"""

# How importing in python works
"""
from math import sqrt, pi
from math import pi, sqrt as s
import math as math_builtin_python
result = math_builtin_python.sqrt(9) * math_builtin_python.pi
print(result)

# from ahnaf import welcome, ahnaf
import ahnaf  as a
import math

print(dir(math))
print(math.nan, type(math.nan))
a.welcome()
print(a.ahnaf)
"""

# if "__name__ == "__main__"
"""
import ahnaf

ahnaf.welcome()

"""
# os Module
"""
# make a folder

import os

if(not os.path.exists("data")):
    os.mkdir("data")

for i in range(0, 100):
    os.mkdir(f"data/Day{i+1}")
    

# rename a folder
for i in range(0, 100):
    os.rename(f"data/Day{i+1}", f"data/Tutorial {i+1}")
    # or
    os.rename(f"data/Tutorial{i+1}", f"data/Tutorial {i+1}")
    

# list of os

folders = os.listdir("data")

print(os.getcwd())
os.chdir("/Users")
print(os.getcwd())

for folder in folders:
    print(folder)
    print(os.listdir(f"data/{folder}"))
"""

# local and global variables
"""
x = 14
print(x)

def hello():
  x = 15
  print(f"The local x is {x}")
  print("hello ahanf")
  
print(f"The global x is {x}")
hello()
print(f"The global x is {x}")


x = 10  # global variable

def my_function():
  global x
  x = 7  # this will change the value of the global variable x
  y = 5  # local variable
  print(y)


my_function()
print(x)  # prints 5
# print(y) # this will cause an error because y is a local variable and is not accessible outside of the function
"""

# Opening a File
"""
# READING A FILE

f = open('myfile.txt', 'r')  
# print(f)
text =f.read()
print(text)
f.close()

# WRITING A FILE

f = open('myfile.txt', 'w')
f.write('Hello, world!')
f.close


f = open('myfile2.txt', 'a')
f.write('Hello, world!')
f.close

with open('myfile.txt', 'a') as f:
  f.write("Hey I am inside with")
"""

# readlines() method
"""

f = open('myfile.txt', 'r')
i = 0
while True:
  i = i+1
  line = f.readline()
  if not line:
      break
  m1 = int(line.split(",")[0])
  m2 = int(line.split(",")[1])
  m3 = int(line.split(",")[2])
  print(f"Marks of student {i} in Maths is: {m1*2}")
  print(f"Marks of student {i} in English is: {m2*2}")
  print(f"Marks of student {i} in SST is: {m3*2}")
  
  print(line)


f = open('myfile.txt', 'w')
lines = ['line 1\n', 'line 2\n', 'line 3\n']
f.writelines(lines)
f.close()
"""

# seek() and tell() functions
"""
with open('file.txt', 'r') as f:
  print(type(f))
  # Move to the 10th byte in the file
  f.seek(10)

  # Read the next 5 bytes
  print(f.tell())
  data = f.read(5)
  print(data)

with open('sample.txt', 'w') as f:
  f.write('Hello World!')
  f.truncate(5)

with open('sample.txt', 'r') as f:
  print(f.read())
"""

# Lambda Functions

# def double(x):
#   return x*2
"""
def appl(fx, value):
  return 6 + fx(value)

double = lambda x: x * 2
cube = lambda x: x * x * x
avg = lambda x, y, z: (x + y + z) / 3

print(double(5))
print(cube(5))
print(avg(3, 5, 10))
print(appl(lambda x: x * x , 2))
"""

# Map, Filter and Reduce
"""

# MAP
def cude(x):
  return x*x*x

print (cude(2))

l = [1,2,3,4,5,6,7,8,9]
# newl = []
# for item in l:
#   newl.append (cude(item))

newl = list(map(cude,l))
newl = list(map(lambda x: x*x*x, l))
print (newl)

# filter

def fun(a):
  return a>4

newnewl = list(filter(fun,l))
print (newnewl)

# reduce

from functools import reduce

# List of numbers
numbers = [1, 2, 3, 4, 5] 
# Calculate the sum of the numbers using the reduce function
def mysum(x, y):
  return x + y

sum = reduce(mysum, numbers)

# Print the sum
print(sum)

"""

# 'is' vs '=='
"""
# a = 4
a = None
# b = "4"
b = None

# print (type (b))
print (a is b) # exact location of object in memory
print(a is None)
print (a == b) # value
"""

# Object-oriented programming
"""
def hello():
  print("hello")

hello()
sales1 = 6000
profit1 = 2000
ad1 = 1000  

# rajeev.sales

sales2 = 6000
profit2 = 2000
ad2 = 1000 
# vikrant.sales

sales3 = 6000
profit3 = 2000
ad3 = 1000


RailwayForm   ---> Class [blueprint]
harry --> harry ki info wala form --> Object [entity]
tom --> tom ki info wala form --> Object [entity]
shubham -- shubham ki info wala form --> Object [entity]
# shubham.changeName("Shubhi")
"""

# Class and Objects
"""
class Person:
  name = "Harry"
  occupation = "Accountant"
  networth = 10
  def info(self):
    print(f"{self.name} is a {self.occupation} ")
  

a = Person()
b = Person()
c = Person()

a.name ="Ahnaf"
a.occupation = "Software Developer"

b.name = "Nitika"
b.occupation = "HR"

# print(a.name, a.occupation)
a.info()
b.info()
c.info()
"""

# Constructors
"""
class Person:

  def __init__(self, name, occ):
    print("Hey I am a person")
    self.name = name
    self.occ = occ

  def info(self):
    print(f"{self.name} is a {self.occ}")


a = Person("Harry", "Developer")
b = Person("Divya", "HR")
a.info()
b.info()
# print(a.name)
# a.name = "Ramisa"
# a.occ ="HR"
"""

# Decorators
"""

def greet(fx):

  def mfx(*args, **kwargs):
    print("Good Morning")
    fx(*args, **kwargs)
    print("Thanks for using this function")

  return mfx

@greet
def hello():
  print("Hello world")

@greet
def add(a, b):
  print(a + b)
  
# greet(hello)()
hello()
# greet(add)(1, 2)
add(1,2)
"""

# Getters and Setters
"""
class MyClass:
  def __init__(self, value):
      self._value = value
    
  def show(self):
    print(f"Value is {self._value}")
    
  @property
  def ten_value(self):
      return 10* self._value

  @ten_value.setter
  def ten_value(self, new_value):
      self._value = new_value/10

obj = MyClass(10)
obj.ten_value = 667
print(obj.ten_value)
obj.show()
"""

# Inheritance
"""
class Employee:
  def __init__(self,name,Id):
    self.name = name
    self.Id = Id

  def showDetails(self):
    print (f" The name of Employee:{self.name} is {self.Id}")

class programmer(Employee):
  def showLanguage(self):
   print (" The default langauge is python")


e = Employee("Ahnaf", 113)
e.showDetails()
e2 = programmer("Harry", 4100)
e2.showDetails()
e2.showLanguage()
"""

# Access Specifiers/Modifiers
"""
class Employee:
  def __init__(self):
    self.__name = "Ahnaf"

a = Employee()
# print(a.__name) connot be acessed directly
print(a._Employee__name) # connot be acessed directly

print(a.__dir__())



class Student:
  def __init__(self):
      self._name = "Harry"

  def _funName(self):      # protected method
      return "CodeWithHarry"

class Subject(Student):       #inherited class
  pass

obj = Student()
obj1 = Subject()
print(dir(obj))

# calling by object of Student class
print(obj._name)      
print(obj._funName())     
# calling by object of Subject class
print(obj1._name)    
print(obj1._funName())

"""
# Static method
"""
class Math:
  def __init__(self, num):
    self.num = num 

  def addtonum(self, n):
    self.num = self.num + n
  
  @staticmethod
  def add(a, b):
      return a + b

# result = Math.add(1, 2)
# print(result) # Output: 3
a = Math(5)
print(a.num)
a.addtonum(6)
print(a.num)

print(Math.add(7, 2)) 
print(a.add(7, 2)) 
"""

# Instance vs class variables
"""
class Employee:
  companyName = "Apple"
  noOfEmployees = 0
  def __init__(self, name):
    self.name = name
    self.raise_amount = 0.02
    
    Employee.noOfEmployees +=1
  def showDetails(self):
  
    print(f"The name of the Employee is {self.name} and the raise amount in {self.noOfEmployees} sized {self.companyName} is {self.raise_amount}")

# Employee.showDetails(emp1)
emp1 = Employee("Harry")
emp1.raise_amount = 0.3
emp1.companyName = "Apple India" 
emp1.showDetails()

Employee.companyName = "Google"
print(Employee.companyName)
emp2 = Employee("Rohan")
emp2.companyName = "Nestle"
emp2.showDetails()

"""

# Class Methods
"""
class Employee:
  company = "Apple"
  def show(self):
      print(f"The name is {self.name} and company is {self.company}")

  @classmethod
  def changeCompany(cls, newCompany):
    cls.company = newCompany

e1 = Employee()
e1.name = "Harry"
e1.show()
e1.changeCompany("Tesla")
e1.show()
print(Employee.company)
"""

# Class Methods as Alternative Constructors
"""
class Employee:
  def __init__(self, name, salary):
    self.name = name 
    self.salary = salary

  @classmethod
  def fromStr(cls, string):
    return cls(string.split("-")[0], int(string.split("-")[1]))

e1 = Employee("Harry", 12000)
print(e1.name)
print(e1.salary)

string = "John-12000"
e2 = Employee.fromStr(string)
print(e2.name)
print(e2.salary)

class Person:
  def __init__(self, name, age):
      self.name = name
      self.age = age

  @classmethod
  def from_string(cls, string):
      name, age = string.split(',')
      return cls(name, int(age))

person = Person.from_string("John Doe, 30")
print(person.name, person.age)
"""

# dir(), __dict__ and help() methods
"""
x = [1, 2, 3]
print(dir(x))

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age
p = Person("John", 30)
print(p.__dict__)

# print(help(Person))

print(help(str))

"""

# Super keyword
"""

class ParentClass:
  def parent_method(self):
      print("This is the parent method.")

class ChildClass(ParentClass):
  def parent_method(self):
    print("Ahnaf")
    super().parent_method()
  def child_method(self):
      print("This is the child method.")
      super().parent_method()

child_object = ChildClass()
child_object.child_method()
child_object.parent_method()


class Employee:
  def __init__(self, name, id):
    self.name = name
    self.id = id

class Programmer(Employee):
  def __init__(self, name, id, lang):
    super().__init__( name, id)
    self.lang = lang

rohan = Employee("Rohan Das", "420")
harry = Programmer("Harry", "2345", "Python")
print(harry.name)
print(harry.id)
print(harry.lang)
"""

# Magic/Dunder Methods
"""
from emp import Employee

e = Employee("Harry")
print(str(e))
print(repr(e))
# print(e.name)
# print(len(e))
e()
"""

# Method Overriding
"""
class Shape:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def area(self):
      return self.x * self.y

class Circle(Shape):
    def __init__(self, radius):
      self.radius = radius
      super().__init__(radius, radius)

    def area(self):
        return 3.14 *  super().area()

rec = Shape(3, 5)
print(rec.area())

c = Circle(5)
print(c.area())
"""

# Operator Overloading
"""
class Vector:
  def __init__(self, i, j, k):
    self.i = i
    self.j = j
    self.k = k

  def __str__(self):
    return f"{self.i}i + {self.j}j + {self.k}k"

  def __add__(self, x):
    return Vector(self.i + x.i,  self.j+x.j, self.k+x.k) 
v1 = Vector(3, 5, 6)
print(v1)

v2 = Vector(1, 2, 9)
print(v2)

print(v1 + v2)
print(type(v1 + v2))
"""

# Single Inheritance
"""
class Animal:
  def __init__(self, name, species):
      self.name = name
      self.species = species

  def make_sound(self):
      print("Sound made by the animal")

class Dog(Animal):
  def __init__(self, name, breed):
      Animal.__init__(self, name, species="Dog")
      self.breed = breed

  def make_sound(self):
      print("Bark!")

d = Dog("Dog", "Doggerman")
d.make_sound()

a = Animal("Dog", "Dog")
a.make_sound()
"""

# Multiple Inheritance
"""
class Employee:
  def __init__(self, name):
    self.name = name
  def show(self):
    print(f"The name is {self.name}")

class Dancer:
  def __init__(self, dance):
    self.dance = dance

  def show(self):
    print(f"The dance is {self.dance}")

class DancerEmployee(Employee, Dancer):
  def __init__(self, dance, name):
    self.dance = dance
    self.name = name

o  = DancerEmployee("Kathak", "Shivani")
print(o.name)
print(o.dance)
o.show() 
print(DancerEmployee.mro())
"""

# Multilevel Inheritance
"""
class Animal:
  def __init__(self, name, species):
      self.name = name
      self.species = species

  def show_details(self):
      print(f"Name: {self.name}")
      print(f"Species: {self.species}")

class Dog(Animal):
  def __init__(self, name, breed):
      Animal.__init__(self, name, species="Dog")
      self.breed = breed

  def show_details(self):
      Animal.show_details(self)
      print(f"Breed: {self.breed}")

class GoldenRetriever(Dog):
  def __init__(self, name, color):
      Dog.__init__(self, name, breed="Golden Retriever")
      self.color = color

  def show_details(self):
      Dog.show_details(self)
      print(f"Color: {self.color}")

o = GoldenRetriever("Tommy", "Black" )
o.show_details()

o = Dog("tommy", "Black")
o.show_details()
print(GoldenRetriever.mro())
"""

# Hybrid Inheritance
"""
# Example of Hybrid Inheritance 
class BaseClass:
  pass

class Derived1(BaseClass):
  pass  

class Derived2(BaseClass):
  pass  

class Derived3(Derived1, Derived2):
  pass
"""
# Hierarchical Inheritance
"""
class BaseClass:
  pass

class D1(BaseClass):
  pass

class D2(BaseClass):
  pass

class D3(D1):
  pass

class D4(D1):
  pass

class D5(D2):
  pass

class D6(D2):
  pass
"""

# Time Module
"""
import time 

def usingWhile():
  i = 0
  while i<50000:
    i = i +1
    print(i) 

def usingFor():
  for i in range(50000):
    print(i)

init = time.time()
usingFor()
t1 = time.time() - init
init = time.time()
usingWhile()
print(time.time() - init)
print(t1)

print(4)
time.sleep(3)
print("This is printed after 3 seconds")

t = time.localtime()
formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", t)

print(formatted_time) 
"""

# command line utility
"""
import argparse
import requests

def download_file(url, local_filename): 
  if local_filename is None:
    local_filename = url.split('/')[-1]
    # NOTE the stream=True parameter below
  with requests.get(url, stream=True) as r:
      r.raise_for_status()
      with open(local_filename, 'wb') as f:
          for chunk in r.iter_content(chunk_size=8192): 
              # If you have chunk encoded response uncomment if
              # and set chunk_size parameter to None.
              #if chunk: 
              f.write(chunk)
  return local_filename

parser = argparse.ArgumentParser()

# Add command line arguments
parser.add_argument("url", help="Url of the file to download")
# parser.add_argument("output", help="by which name do you want to save your file")
parser.add_argument("-o", "--output", type=str, help="Name of the file", default=None)

# Parse the arguments
args = parser.parse_args()

# Use the arguments in your code
print(args.url)
print(args.output, type(args.output))
download_file(args.url, args.output)

"                                              I don't understand anything                                   "
"""

# Walrus Operator
"""
# walrus operator :=

# new to Python 3.8
# assignment expression aka walrus operator
# assigns values to variables as part of a larger expression

happy = False
print(happy)

print(happy := True)

foods = list()
while True:
  food = input("What food do you like?: ")
  if food == "quit":
      break
  foods.append(food)


foods = list()
while (food := input("What food do you like?: ")) != "quit":
    foods.append(food)
"""

# Shutil Module
"""
import shutil
import os

shutil.copy("main.py", "main2.py")
shutil.copytree(".tutorial", "mytutorial")
shutil.move(".tutorial/file.file", "file.file")
shutil.rmtree("mytutorial")
os.remove("file.file")
"""

# Requests Module
"""
import requests 
from bs4 import BeautifulSoup
url = "https://www.codewithharry.com/blogpost/django-cheatsheet/"
r = requests.get(url)
print(r.text)


soup = BeautifulSoup(r.text, 'html.parser')
print(soup.prettify())
for heading in soup.find_all("h2"):
  print(heading.text)


url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": 'harry',
    "body": 'bhai',
    "userId": 12,
  }
headers =  {
    'Content-type': 'application/json; charset=UTF-8',
  }
response = requests.post(url, headers=headers, json=data)

print(response.text)
"""

# Generators
"""
def my_generator():
  for i in range(500000000):
    # Complex computations
    yield i

gen = my_generator()
# print(next(gen))
# print(next(gen))
# print(next(gen))

for j in  gen:
 print(j)
"""

# Function Caching
"""
from functools import lru_cache
import time

@lru_cache(maxsize=None)
def fx(n):
  time.sleep(5)
  return n*5


print(fx(20))
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")

print(fx(20))
print("done for 20")
print(fx(2))
print("done for 2")
print(fx(6))
print("done for 6")
print(fx(61))
print("done for 61")
# Output: 6765
"""

# Regular Expressions
"""
import re

pattern = r"[A-Z]+yclone"
text = '''Cyclone Dumazile was a strong tropical cyclone in the South-West Indian Ocean that affected Madagascar and Réunion in early March 2018. Dumazile originated from a cyclone Dyclone low-pressure area that formed near Agaléga on 27 February. It became a tropical disturbance on 2 March, and was named the next day after attaining tropical storm status. Dumazile reached its peak intensity on 5 March, with 10-minute sustained winds of 165 km/h (105 mph), 1-minute sustained winds of 205 km/h (125 mph), and a central atmospheric pressure of 945 hPa (27.91 inHg). As it tracked southeastwards, Dumazile weakened steadily over the next couple of days due to wind shear, and became a post-tropical cyclone on 7 March

'''

match = re.search(pattern, text)
print(match)

matches = re.finditer(pattern, text)

for match in matches:
  print(match.span())
  print(text[match.span()[0]: match.span()[1]])
"""

print("hi")
