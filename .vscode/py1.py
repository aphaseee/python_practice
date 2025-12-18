#a = 5
#b = 10
#print("Sum:", a + b)    

#print("hello world")
#the_world_is_flat = True
#if the_world_is_flat:
#    print("Be careful not to fall off!")

# Make the script executable
# Run the script directly from the command line after making it executable
# The output will be:
# hello world
# Be careful not to fall off!   
#else :
#    print("The world is round!")

#print("Goodbye!")


#set operations 
#setA = {1, 2, 3, 4}     
#setB = {3, 4, 5, 6}     
#print(setA.union(setB))  # Output: {1, 2, 3, 4, 5, 6}
#print(setA.intersection(setB))  # Output: {3, 4}
#print(setA.difference(setB))  # Output: {1, 2}      
#print(setA.symmetric_difference(setB))  # Output: {1, 2, 5, 6}  
#print("Goodbye!")
#print(setA|setB)  # Output: {1, 2, 3, 4, 5, 6}
#print(setA&setB)  # Output: {3, 4}
#print(setA-setB)  # Output: {1, 2}
#print(setA^setB)  # Output: {1, 2, 5, 6}


#functions
#def greet():
#    print("Hello, Charlie!")
#greet()    
  # Output: Hello, Charlie!
#def add_numbers(x, y):
#    return x + y    
#result = add_numbers(3, 7)
#print("Sum:", result)  # Output: Sum: 10    
#def factorial(n):
#    if n == 0:
#       return 1
#   else:
#        return n * factorial(n - 1)
#print("Factorial of 5:", factorial(5))  # Output: Factorial of 5: 120   
#print("Goodbye!")
#def check_vlan(vlan_id):
#    if 1 <= vlan_id <= 4094:
 #       return "Valid VLAN ID"
  #  else:
   #     return "Invalid VLAN ID"    
    
#print(check_vlan(100))   # Output: Valid VLAN ID
#print(check_vlan(5000))  # Output: Invalid VLAN ID  

#print("Hello!")
#name = input("Enter your name: ")
#print("Hello, " + name + "!")

#def greet(age):
#    if age >= 18:
#        return  "A user"
#    else:
#        return "A minor"
#user_age = int(input("your age:"))
#status = greet(user_age)
#print(status)    

numbers = [1, 2, 3, 4, 5]
squared_numbers = [x**2 for x in numbers if x % 2 == 0]
print("Squared even numbers:", squared_numbers)  # Output: Squared even numbers: [4, 16]

def check_vlan(vlan_id):
    if 1<= vlan_id <= 4094:
        return "Valid VLAN ID"
    else:
        return "Invalid VLAN ID"
    
vlan_to_apply = 300
result = check_vlan(vlan_to_apply)
if result == "valid VLAN ID":
    print(f"Applying VLAN ID {vlan_to_apply} to the interface.")
else:
    print("Error: Invalid VLAN ID. Cannot apply to the interface.") 

vlan_id = 10
if check_vlan(vlan_id) == "Valid VLAN ID":
    print(f"Config snippet: vlan {vlan_id}\nint fa0/1\n switchport access vlan {vlan_id}")
else:
    print("Skip invalid VLAN config.")  

class Employee:
    def __init__(self, name, salary):
        self.name = name          # public
        self.__salary = salary    # private

    def show_salary(self):
        print("Salary:", self.__salary)


emp = Employee("Ravi", 60000)
print(emp.name)          # Public accessible
emp.show_salary()        # Accessing private correctly
# print(emp.__salary)    # Error: Not accessible directly
class Employee:
    def __init__(self, name):
        self.name = name   # public attribute

    def display_name(self):   # public method
        print(self.name)

emp = Employee("John")
emp.display_name()   # Accessible
print(emp.name)      # Accessible

print('Hello, World!')

family = "Catalyst"
platform_number = 9300
interface_enabled = True
print(family, platform_number, interface_enabled)

print(f"Switch {family} {platform_number} interface is enabled: {interface_enabled}")


def from_bytes(bytes, byteorder='big', signed=False):
    if byteorder == 'little':
        little_ordered = list(bytes)
    elif byteorder == 'big':
        little_ordered = list(reversed(bytes))
    else:
        raise ValueError("byteorder must be either 'little' or 'big'")

    n = sum(b << i*8 for i, b in enumerate(little_ordered))
    if signed and little_ordered and (little_ordered[-1] & 0x80):
        n -= 1 << 8*len(little_ordered)

    return n
print(from_bytes(b'\x01\x02\x03\x04'))
