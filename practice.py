'''class student:

    def __init__(self,name,house):
        self.name=name
        self.house=house

s1=student('harry','gryffindor')
print(f"{s1.name} from {s1.house}")

s1=student()   #object

s1.name='harry'
s1.age=16
s1.house='gryffindor'

print(f"{s1.name} from {s1.house}")
'''

'''
class Student:
    # 1. __init__ method: Naya object bante hi automatic chalta hai (Constructor)
    # 'self' current object ko refer karta hai jisme data save hoga
    def __init__(self, name, house, patronus):
        
        # Validation: Agar name khali (empty) hai toh error throw karo
        if not name:
            raise ValueError("Missing name")
            
        # Validation: House sirf in 4 valid options mein se hi hona chahiye
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
            
        # Instance variables: Object ke andar values store karna
        self.name = name
        self.house = house
        self.patronus = patronus  # Patronus ek normal attribute hai (e.g., "Stag")

    # 2. __str__ method: Jab object ko direct print(student) karte hain toh yeh chalta hai
    # Yeh memory address ki jagah ek readable string return karta hai
    def __str__(self):
        return f"{self.name} from {self.house}"

    # 3. Custom method: Yeh humara apna banaya hua function hai (built-in nahi hai)
    # Yeh object ke patronus ke hisaab se alag emoji/output return karega
    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐴"
            case "Otter":
                return "🦦"
            case "Jack Russell terrier":
                return "🐶"
            case _:
                # Agar koi aur patronus ho ya blank ho toh default magic wand return karega
                return "🪄"


def main():
    # User se input lekar Student object banana
    student = get_student()
    print("Expecto Patronum!")
    # Custom method charm() ko call karna
    print(student.charm())


def get_student():
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")
    # Student class ka naya object bana kar return karna
    return Student(name, house, patronus)


if __name__ == "__main__":
    main()'''

# ==================== DEFINITION (Inheritance - CS50P Lecture 8) ====================
# Inheritance kya hai?
# - Inheritance OOP ka ek concept hai jisme ek class (Child / Subclass) doosri class
#   (Parent / Superclass) ke attributes aur methods ko inherit (apna) karti hai.
# - Fayda: Code repeat nahi karna padta (DRY - Don't Repeat Yourself). Common logic Parent
#   class mein likhte hain, aur specific logic Child classes mein.
# - Syntax: `class ChildClass(ParentClass):`
# - `super()` function ka use Parent class ke `__init__` ya methods ko call karne ke liye hota hai.
# ======================================================================================


# -------------------- CS50P EXAMPLE: Wizard, Student, Professor --------------------
# Problem: `Student` aur `Professor` dono ke paas `name` hota hai aur dono mein `if not name:`
# ka validation same tha. Is duplication ko hatane ke liye ek common Parent class `Wizard` banayi.

class Wizard:  # Parent Class (Superclass / Base Class)
    def __init__(self, name):
        # Common validation sirf ek hi jagah likha gaya hai
        if not name:
            raise ValueError("Missing name")
        self.name = name

    def __str__(self):
        return f"Wizard: {self.name}"


class Student(Wizard):  # Child Class (Subclass) -> `Wizard` se inherit kar rahi hai
    def __init__(self, name, house):
        # `super()` Parent class (`Wizard`) ko refer karta hai
        # `super().__init__(name)` se `Wizard` ka `__init__` chalega aur `self.name` set/validate hoga
        super().__init__(name)
        self.house = house  # `Student` ka apna extra attribute

    def __str__(self):
        return f"{self.name} from {self.house}"


class Professor(Wizard):  # Child Class (Subclass) -> ye bhi `Wizard` se inherit kar rahi hai
    def __init__(self, name, subject):
        # Dobara `if not name:` likhne ki zaroorat nahi — `Wizard` handle kar lega
        super().__init__(name)
        self.subject = subject  # `Professor` ka apna extra attribute

    def __str__(self):
        return f"Professor {self.name} teaches {self.subject}"


# -------------------- USAGE EXAMPLES --------------------
wizard = Wizard("Albus")
student = Student("Harry", "Gryffindor")
professor = Professor("Severus", "Defense Against the Dark Arts")

print(wizard)     # Output: Wizard: Albus
print(student)    # Output: Harry from Gryffindor
print(professor)  # Output: Professor Severus teaches Defense Against the Dark Arts


# -------------------- BONUS: Python Exception Hierarchy (CS50P Mention) --------------------
# Python mein built-in exceptions bhi Inheritance ka use karte hain!
# BaseException
#  +-- Exception
#       +-- ValueError
#       +-- TypeError
#       +-- ZeroDivisionError
# Isliye `except Exception:` likhne par uske saare child errors catch ho jaate hain.


# ==================== QUICK REVISION POINTS ====================
# 1. Parent / Superclass -> `Wizard` (common attributes & validation rakhta hai)
# 2. Child / Subclass    -> `Student(Wizard)` aur `Professor(Wizard)`
# 3. `super().__init__(name)` -> Parent class ke constructor ko call karta hai
# 4. Main Goal -> Duplicate code hatana aur clean hierarchy banana
# ===============================================================

