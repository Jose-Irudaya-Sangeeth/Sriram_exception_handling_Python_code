#exception Handling
# 1. zero division error
# a = int(input("enter a number:"))
# print(10/a)

# try -> try to run the unicode
# except -> if any error happens except will run

try:
  a = int(input("enter a number:"))
  print(10/a)
  
except ZeroDivisionError:
  print("You cannot divide by zero")
  
except ValueError:
  print("please enter numbers only")

else:
  print("program executed successfully")
  
finally:
  print("program ended")

try:
  age = int(input("enter your age:"))
  print("your age is:",age)
  
except ValueError:
  print("Please enter age in numbers only")


def age_check():
  try:
    age = int(input("Enter your age: "))
    if age < 0:
      print("invalid age")
    else:
      print("age Recorded",age)
  except ValueError:
    print("Enter age in numbers only")
    
age_check()


try:
  a = int(input("enter a number: "))
  print(10 / a)
  
except Exception as e:
  print("Error:",e)
    
 # Exception - Parent of all errors
 #   e - stores error messages

# Create custom / own exception 
class InvalidAgeError(Exception):
  pass

# raise
# "We can create our own error when rules are broken" 
try:
 age = int(input("Enter age: "))
 if age < 0:
   raise InvalidAgeError("Age must not be negative")
 print("Age accepeted")
except InvalidAgeError as e:
   print(e)
except ValueError:
   print("Enter Numbers only")

# Create custom / own exception 
class LoginError(Exception):
  pass

# raise
# "We can create our own error when rules are broken" 
try:
 password = int(input("Enter Password: "))
 if len(password) < 6:
   raise LoginError("password too short")
 print("Login Successful")
except LoginError as e:
   print("Login failed:",e)