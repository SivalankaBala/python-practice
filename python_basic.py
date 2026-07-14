# variables in python -store data using names
"""
name="obito"
age=20
percentage=90.5
isCorrect=True

print(name, age, percentage, isCorrect)

print(f"{name}-{age}-{percentage}-{isCorrect}")   # using: f-strings

print(name +"-"+ str(age) +"-"+ str(percentage) +"-"+ str(isCorrect))    # using: string concatenation

print("{}-{}-{}-{}".format(name, age, percentage, isCorrect))     # using: string formatting .format()

print(name,age,sep="-")               

x=10
x=20
print(x)  # output: 20 (the value of x is updated to 20)

"""




#operators in python - arthmetic, assignment, comparison, logical, bitwise, identity, membership
'''
a=10
b=5
x=True
y=False

print(a*b) #arithmetic operator: +, -, *, /, %, **, //

a+=b
print(a) #assignment operator: =, +=, -=, *=, /=, %=, **=, //=

print(a==b) #comparison operator: ==, !=, >, <, >=, <=

print(x or y) #logical operator: and, or, not

print(a & b) #bitwise operator: &, |, ^, ~, <<, >>

print(a is b) #identity operator: is, is not

print(a in [10, 20, 30]) #membership operator: in, not in

'''


#typecasting in python - converting one data type to another
'''
x=12

print(type(x)) #identify the type

x=float(x)    #typecasting to int(),float(),str(),bool()
print(x)

'''



#input in python-Take user input using input()
'''
x=input("Enter your name: ")    #input() function always returns string data type
print(x)

y=int(input("Enter your age: "))   #typecasting to int
print(y)

print(type(x))   #identify the type
print(type(y))   #identify the type

'''



#conditional statements  - if, elif, else 
'''
age=int(input("Enter your age: ")) 

if age>60:
    print("You are senior citizen")
elif age>=18:
    print("You are adult")
elif age>=13 and age<18:
    print("You are teenager")
    
else:
    print("You are child")
    

# conditional statements - nested if

age = int(input("Enter your age: "))
if age >= 18:
    print("You are adult")
    if age >= 60:
        print("You are senior citizen")
else:
    print("You are child")

'''

  
#loops - loop are used to repeat a block of code multiple times until a certain condition is met.

'''
    #for loop
for i in range(5):
    print("tobi")   #print  5 times

for i in range(1, 6):
    print(i)   #print numbers from 1 to 5  

for i in range(1, 11, 2):
    print(i)   #print odd numbers from 1 to 10  
         

    
    # for loop with if-else combination      
for i in range(1,6):
    if i==3:
        print("true")
    else :
        print("false")   

        
    #for loop to iterate through a string
name ="obito" 
for a in name:
    print(a)   #print each character of the string on a new line

for a in name:    
    print(a,end=" ")   #print each character of the string on the same line with a space in between

for a in name:    
    print(a,end="-")   #print each character of the string on the same line with a hyphen in between



    #while loop  -while loop repeats a block of code as long as a condition is true
j=1
while j<=5:
    print("tobi")   #print  5 times
    j+=1

j=1
while j<=5:
    print("tobi")   #print  3 times
    j+=2   

name=input("enter your name:")
while name=="":
    name=input("enter your name:")  #keep asking for input until the user enters a non-empty string


#    -   small example of while loop to check for correct password

password=""
password=input("enter your password:")
while password!="admin123":    
    password=input("enter your password:")  #keep asking for input until the user enters the correct password
print("login successful")

'''

#lists in python - lists are used to store multiple items in a single variable. Lists are ordered, changeable, and allow duplicate values.
                   #lists operations -changing, adding, removing, sorting, clearing elements in a list
'''                   
numbers=[10, 20, 30, 40, 50]
print(numbers)

numbers[3]=100   #change the value of the  element
print(numbers)

numbers.append(60)   #add an element to the end of the list
numbers.append(70)
print(numbers)

numbers.insert(2, 25)   #add an element at a specific index
print(numbers)

numbers.remove(30)   #remove an element from the list
print(numbers)

numbers.pop()   #remove the last element from the list
numbers.pop(2)   #remove an element at a specific index
print(numbers)

numbers.sort()   #sort the list in ascending order
print(numbers)

numbers.sort(reverse=True)   #sort the list in descending order
print(numbers)

numbers.clear()   #remove all elements from the list
print(numbers)
'''

#Tuples in python - tuples are used to store multiple items in a single variable.
# Tuples are ordered, unchangeable, and allow duplicate values, and collections using parentheses ().
#Tuples operations -count(), index(),len(), slicing, concatenation, repetition
'''
t1=(10, 20, 30, 40, 50,50)
print(t1)

print(t1[2])   #accessing an element using index

print(t1.count(20))   #count the number of occurrences of an element ,output: 1 (20 occurs once in the tuple)
print(t1.count(50))   #output: 2 (50  in two places in the tuple)

print(t1.index(30))   #identify the index of the first occurrence of an element, output: 2 (30 is at index 2 in the tuple)
print(t1.index(50))   #output: 4 (the first occurrence of 50 is at index 4 in the tuple)

print(len(t1))   #find the length of the tuple

print(t1[1:4])   #slicing a tuple

t2=(60, 70)
print(t1+t2)   #concatenation of tuples
print(t1*2)   #repetition of a tuple
'''


#sets in python - sets are used to store multiple items in a single variable. Sets are unordered collections, unchangeable, and do not allow duplicate values, and collections using curly braces {}.
#Sets operations - add(), update(), remove(), discard(), pop(), clear(), union(), intersection, difference(), symmetric_difference()

'''
my_set={10, 20, 30,10,20}   #duplicate values will be removed automatically
print(my_set) 

print(20 in my_set)   #check if an element is present in the set, output: True

print(len(my_set))   #find the length of the set, output: 3

my_set.add(40) #add an element to the set
print(my_set)

my_set.update([50, 60])   #add multiple elements to the set
print(my_set)   

my_set.remove(30)   #remove an element from the set
print(my_set)
my_set.discard(22)   #remove an element from the set, if the element is not present, it will not raise an error
print(my_set)

my_set.pop()   #remove and return an arbitrary element from the set
print(my_set)

my_set.clear()   #remove all elements from the set
print(my_set)



a={10, 20, 30}
b={20, 30, 40}

print(a | b)   #find the union of two sets using the | operator
print(a.union(b))   #find the union of two sets ,output: {10, 20, 30, 40}

print(a & b)   #find the intersection of two sets using the & operator
print(a.intersection(b))   #find the same values of two sets ,output: {20, 30}

print(a - b)   #find the difference of two sets using the - operator
print(a.difference(b))   #find the difference of two sets ,output: {10}

print(a ^ b)   #find the symmetric difference of two sets using the ^ operator
print(a.symmetric_difference(b))   #find the symmetric difference of two sets ,output: {10, 40} (the elements that are in either set but not in both)  
     
'''



#dictionaries in python - dictionaries are used to store data values in key:value pairs. Dictionaries are ordered, changeable, and do not allow duplicate keys, and collections using curly braces {}.
#Dictionaries operations - get(), keys(), values(), items(), update(), pop(), popitem()

#Ex:{"name":"obito"} ,name is a "key" and obito is a "value"
'''
dict1={"name":"obito", "age":20, 
       "percentage":90.5,"isCorrect":True}
print(dict1)

print(dict1["age"])   #accessing a value using a key

dict1["age"]=21   #changing the value of a key
print(dict1)    

dict1["city"]="hidden leaf"   #adding a new key-value pair to the dictionary
print(dict1)

dict1.popitem()   #removing the last inserted key-value pair
print(dict1)

dict1.pop("percentage")   #removing a key-value pair from the dictionary using the key
print(dict1)

dict1.update({"percentage":95.5})   #updating the value of an existing key
print(dict1)    

print(dict1.clear())   #removing all key-value pairs

print(dict1.get("name"))   #getting the value of a key using the get() method, o/p: obito

print(dict1.keys())   #getting a list of all keys in the dictionary, o/p: dict_keys(['name', 'age', 'isCorrect'])
print(dict1.values())   #getting a list of all values in the dictionary, o/p: dict_values(['obito', 21, True])
print(dict1.items())   #getting a list of all key-value pairs in the dictionary ,o/p: dict_items([('name', 'obito'), ('age', 21), ('isCorrect', True)])

print("name" in dict1)   #checking if a key is present in the dictionary, o/p: True

'''


#functions in python - functions are reusable blocks of code that perform a specific task. it is using def
#  Functions types: 
#                   -default arguments, 
#                   -keyword arguments, 
#                   -variable-length arguments, 
#                   -lambda functions,
#                   -multiple return values,
#                   -list as arguments,
'''
def rudo():
    print("hello world")   #defining a function
rudo()   #calling the function


def yagami(a,b):
    return a*b   #defining a function that returns a value
result = yagami(10, 20)
print(result)   #calling the function and printing the returned value


def wish(name="guest"):
    print("hello" ,name)  #defining a function with a default argument
wish()   #calling the function without an argument, o/p: hello guest
wish("obito")   #calling the function with an argument, o/p: hello obito


def info():
    print("name: obito")   #defining a function with no parameters
    print("age: 20")
    print("percentage: 90.5")

def info(name, age, percentage):
    print("name:", name)   #defining a function with parameters
    print("age:", age)
    print("percentage:", percentage)    

def details(name,age):
    print(name,age)
details(age=20, name="obito")   #calling a function with keyword arguments


def calc(a,b):
    return a+b,a*b

add,mul=calc(10,20)
print(add,mul)   #calling a function that returns multiple values



lists1=[10, 20, 30]
def calc1(numbers):
    return sum(numbers), max(numbers), min(numbers)   #defining a function that takes a list as an argument and returns the sum, maximum, and minimum of the list
sum1, max1, min1 = calc1(lists1)
print(sum1, max1, min1)   #calling a function that returns multiple values

def info(name, *args, **kwargs):  #defining a function using variable-length argument
    print(name,args,kwargs)         # *args->collects multiple arguments into a tuple.
    print(args)                     # **kwargs-> collects multiple keyword arguments into a dictionary.
    print(kwargs)
info(
    "Obito",
    20,
    90.5,
    course="Python",
    city="Bangalore"
)


square=lambda x: x*x   #defining a lambda function that takes one argument and returns the square of the argument
print(square(5))   #calling the lambda function, o/p: 25 
 
'''



#string methods helps us change,search,or format text easily.
 # string methods - upper(), lower(), title(), capitalize(), strip(), replace(), split(), join(), find(), count(), isdigit(), isalpha()
'''

text="obito uchiha"
print(text.upper())   #converting  to uppercase, o/p: OBITO UCHIHA
print(text.lower())   #converting  to lowercase, o/p: obito uchiha
print(text.title())   #converting  to title case, o/p: Obito Uchiha
print(text.capitalize())   #converting  to capitalize case, o/p: Obito uchiha
print(text.strip())   #remove the start and end whitespace from the string, o/p: obito uchiha
print(text.replace("obito", "tobi"))   #replacing a substring with another substring, o/p: tobi uchiha
print(text.split())   #splitting the string into a list of substrings, o/p: ['obito', 'uchiha']
print("-".join(["obito", "tobi"]))   #joining a list of strings with a delimiter, o/p: obito-tobi
print(text.find("o"))   #finding the index of a substring, o/p: 0
print(text.count("o"))   #counting the occurrences of a substring, o/p: 2
print(text.isdigit())   #checking if the string contains only digits, o/p: False
print(text.isalpha())   #checking if the string contains only alphabetic characters, o/p: False

'''

#list comprehension in python :
#  - list comprehension is a short way to create lists. 
#  -it uses one line instead of a loop.
# -list comprehension syntax: [expression for item in iterable if condition]
#  -it makes code shord and easy to read, we can also add conditions inside it.

'''
nums=[i for i in range(1, 6)]   #creating a list of numbers using list comprehension
print(nums)   #o/p: [1, 2, 3, 4, 5]

squares = [i * i for i in range(1, 6)] 
print(squares)   #creating a list of squares using list comprehension o/p: [1, 4, 9, 16, 25]

nums2=[i for i in range(1, 11) if i%2==0]   #creating a list of even numbers using list comprehension with a if condition
print(nums2)   #o/p: [2, 4, 6, 8, 10]

numbers = [1, 2, 3, 4, 5]
result = ["Even" if n % 2 == 0 else "Odd" for n in numbers] #creating a list of "Even" and "Odd" using list comprehension with a if-else condition
print(result)   #o/p: ['Odd', 'Even', 'Odd', 'Even', 'Odd']

'''

#file handling in python - file handling is used to read and write files in python. it is using open() and close() functions.
#file handling modes - 'r' (read), 'w' (write), 'a' (append), 'x' (create), 'b' (binary), 't' (text)

'''
file=open("data.txt", "w")   #creating a file in "data.txt" → file name, "w" → write mode
file.write("hello world")   #writing to the file
file.close()   #closing the file

with open("data.txt", "w") as file:      #Use with open()
    file.write("hello")      

file=open("data.txt", "r")   #opening the file in read mode
print(file.read() )   #reading  the file, o/p: hello world
file.close()   #closing the file

file = open("data.txt", "a") #opening the file  in append mode
file.write("\nLearning File Handling")  #appending to the file
file.close()  #closing the file


'''


#Exception handling (try-except)
#used to handle runtime errors without stopping the program
'''
try:
    x=10/0
    print(x)
except:
    print("cannot divide by zero")


try:
    num=int(input("enter a number"))
    print(num)     
except:
    print("cannot divide by zero")
else:
    name=input("enter a name")
    print(name) 
finally:
    print("finished")      

'''



#module:
#A module is a python file that contain functions or variables./
#it helps us reuse code.
#file name ends with .py

'''
import module  #import the another file

add=module.add(10,20)
print(add)

sub=module.sub(100,20)
print(sub)
'''

#packages: package is a folder that contains multiple modules.
#👉purpose: organize related modules together
#A package must contain an __init__.py file(can be empty)
#📁 library ->packages
#📃 modules -> Files with .py  ,and  __init__.py
#.py ->Function / variables
'''
module.py file
'''


