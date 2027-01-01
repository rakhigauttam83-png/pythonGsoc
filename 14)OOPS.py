# ==========================================
# OOP (Object-Oriented Programming) Notes
# ==========================================

# 1. WHAT IS OOP?
# - A coding style that organizes code around "objects" instead of just functions.
# - It models real-world things (like a Car, Student, or Bank Account) in code.
# - Main goal: Make code reusable, organized, and easy to maintain.

# 2. CLASS (The Blueprint)
# - A template or design used to create objects.
# - Example: An architect's blueprint for a house (not the actual house yet).

# 3. OBJECT/INSTANCES (The Real Thing)
# - An actual item created using a class blueprint.
# - Example: The physical house built from that blueprint. You can build many houses from one blueprint.

# 4. ATTRIBUTES & METHODS (Inside a Class)
# - Attributes: Variables that store data/properties of an object (e.g., color, speed, name).
# - Methods: Functions inside a class that define what the object can do (e.g., drive(), bark()).
# - __init__: A special method that runs automatically when a new object is created to set its initial values.
# - self: Refers to the current object being created or used.

#--------------------------------------------------------------------------------------------------------------------

# MISTAKE 1: Pehle code ek hi line mein likha tha (without newlines & indentation).
# Python mein proper line breaks aur indentation (spaces) zaroori hain, warna SyntaxError aata hai.

def main():
    # MISTAKE 2: Yahan get_student() ko 2 baar call kiya gaya tha:
    # name = get_student()
    # house = get_student()
    # Problem yeh thi ki get_student() ek saath 2 cheezein (name aur house) tuple banakar return karta hai.
    # 2 baar call karne se user se 2 baar name aur house maanga ja raha tha, aur dono variables mein poora tuple store ho raha tha.

    # SOLUTION: Ek hi baar call karke tuple unpacking use karni chahiye:
    name, house = get_student()
    print(f"{name} from {house}")


def get_student():
    name = input("enter the name pls :- ")
    house = input("enter the house:- ")
    # Yeh function dono values ek saath return kar raha hai (as a tuple)
    return name, house


if __name__ == "__main__":
    main()

#------------------------------------------------------------------------------------------------------------------

# --- TUPLE NOTES (REVISION) ---

# 1. TUPLE KYA HAI?
# Tuple ek ordered collection hai jo IMMUTABLE hota hai.
# Immutable ka matlab: Ek baar banne ke baad iski values change, add, ya delete nahi ho saktin.

# 2. SYNTAX (Likhne ka tarika)
# Round brackets () use hote hain, ya bina brackets ke sirf comma (,) lagane se bhi tuple banta hai.
student = ("Harry", "Gryffindor")
student_without_brackets = "Harry", "Gryffindor"  # Yeh bhi tuple hi hai

# Single item tuple banane ke liye aakhir mein comma (,) lagana zaroori hai:
single_tuple = ("Harry",)  # Agar comma nahi lagaya toh Python ise normal string maan lega

# 3. INDEXING (Values access karna)
# List ki tarah hi 0-based indexing hoti hai:
print(student[0])  # Output: Harry
print(student[1])  # Output: Gryffindor

# 4. IMMUTABILITY (Change kyun nahi hota?)
# Agar aap value badalne ki koshish karenge toh TypeError aayega:
# student[1] = "Ravenclaw"  --> TypeError: 'tuple' object does not support item assignment

# 5. TUPLE PACKING & UNPACKING
# Packing: Function se multiple values comma lagakar return karna (ek tuple mein pack hona)
def get_student():
    return "Padma", "Gryffindor"  # ("Padma", "Gryffindor") tuple return hoga

# Unpacking: Tuple ke items ko alag-alag variables mein nikalna
name, house = get_student()
print(f"{name} from {house}")  # Output: Padma from Gryffindor

# 6. KAB USE KAREIN?
# Jab data fixed rakhna ho aur galti se bhi change hone se bachana ho.
# Agar data baad mein update karna ho (jaise Padma ka house change karna), toh List [] ya Dictionary {} use karein.


# --- DICTIONARY VERSION NOTES  ----------------------------------------------------------------------------------

def main():
    # 1. get_student() se poori dictionary wapas aayegi aur 'student' variable mein store hogi
    student = get_student()
    
    # 2. Dictionary mein values access karne ke liye index (0, 1) ki jagah KEY names ('name', 'house') use hote hain
    # Note: Bahar double quotes "" hain, isliye andar single quotes '' lagaye hain taaki syntax error na aaye
    print(f"{student['name']} from {student['house']}")


def get_student():
    # 3. Ek khali (empty) dictionary banayi gayi hai
    student = {}
    
    # 4. Keys ("name" aur "house") banakar unmein user ka input store kiya gaya hai
    student["name"] = input("Name: ")
    student["house"] = input("House: ")
    
    # 5. Poori dictionary return kar di gayi hai
    return student


if __name__ == "__main__":
    main()

'''
def get_student():
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}

    '''
# ------------------------------------------------------------------------------------------------------------------

# 1. CLASS BANANA (Blueprint)- https://docs.python.org/3/tutorial/classes.html  documentation
# 'class' keyword se apna khud ka data type banate hain (Convention: Naam Capital letter se shuru hota hai)
class Student:
    ...  # '...' (pass) ka matlab abhi class khali hai, ismein attributes baad mein add honge


def main():
    student = get_student()
    # 4. DOT NOTATION SE ACCESS KARNA
    # Dictionary mein student['name'] likhte the, lekin Class/Object mein dot (.) lagate hain:
    print(f"{student.name} from {student.house}")


def get_student():
    # 2. OBJECT BANANA (Instantiation)
    # Student() call karke humne class ka ek naya object (khali form) banaya
    student = Student()
    
    # 3. OBJECT KE ATTRIBUTES SET KARNA
    # Dot (.) lagakar object ke andar variables (attributes) store kiye ja rahe hain
    student.name = input("Name: ")
    student.house = input("House: ")
    
    # Poora student object return kar diya
    return student


if __name__ == "__main__":
    main()

# --- WHY USE CLASS INSTEAD OF FUNCTIONS? (REVISION NOTES) ---

# SAWAL: Jab Tuple ya Dictionary return karne wale function se kaam chal raha hai, toh Class kyun banayein?
# JAWAB: Chhote programs ke liye Tuple/Dict kaafi hain, lekin bade programs mein 4 main cheezon ke liye Class zaroori hoti hai:

# 1. DATA VALIDATION (Galat Data Rokna):
# - Function + Dict mein: Koi bhi student["house"] = "Mars" ya name = "" (khali) daal sakta hai, dictionary use rok nahi sakti.
# - Class mein: Hum __init__ ke andar rules laga sakte hain ki galat data aate hi program ValueError raise kar de.

# 2. ENCAPSULATION (Data aur Functions ko Ek Saath Bandhna):
# - Function wale code mein: Data (dict) alag ghoomta hai aur us par kaam karne wale functions alag likhe hote hain.
# - Class mein: Student ka data (name, house) aur uske actions/methods (jaise charm()) ek hi 'Student' object ke andar rehte hain.

# 3. DATA PROTECTION / SECURITY (Galti se Change Hone se Bachana):
# - Dictionary mein bahar se koi bhi value badal sakta hai: student["house"] = "Wrong".
# - Class mein hum @property (getters/setters) lagakar control kar sakte hain ki kaun aur kaise data badal sakta hai.

# 4. CLEAN STRUCTURE & SCALABILITY (Bade Projects ke Liye):
# - Agar ek student ki 15 details hon (marks, attendance, roll_no, etc.), toh dictionary mein spelling mistake (student['nmae']) aam baat hai.
# - Class ek fixed blueprint deti hai, jisse code clean, readable aur professional banta hai.

# --- PYTHON __init__ METHOD NOTES (HINGLISH COMMENTS) ---

# 1. __init__ KYA HAI?
# - '__init__' ka full form 'initialize' hai (ise Constructor bhi kehte hain).
# - Jab bhi hum class ka naya object banate hain, yeh method AUTOMATICALLY call hota hai.
# - Double underscore (__) ki wajah se ise 'Dunder Method' ya 'Special Method' kehte hain.

# 2. ISKA KAAM KYA HAI?
# - Naye object ke andar shuruati data (instance variables / attributes) store karna.
# - Object banne se pehle data ki checking (validation) karna ki values sahi hain ya nahi.

# 3. 'self' KYUN LIKHTE HAIN?
# - 'self' us naye object ko refer karta hai jo abhi memory mein ban raha hai.
# - Python automatically naye object ko pehle argument ('self') mein pass kar deta hai.

class Student:
    # Object bante hi yeh function automatically chalega:
    def __init__(self, name, house):
        # Validation: Galat data aane par object banne se pehle hi error de dega
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        
        # Naye object (self) ke andar values save ho rahi hain:
        self.name = name
        self.house = house

# --- KAISE KAAM KARTA HAI? ---
# Jaise hi hum Student("Harry", "Gryffindor") likhte hain:
# Step 1: Python memory mein ek khali Student object banata hai.
# Step 2: Automatically __init__(khali_object, "Harry", "Gryffindor") ko call karta hai.
# Step 3: self.name = "Harry" aur self.house = "Gryffindor" set ho jaata hai.
student1 = Student("Harry", "Gryffindor")

print(f"{student1.name} from {student1.house}")  # Output: Harry from Gryffindor


'''
#-----------------------------------------------------------------------------------------------------------------
# --- CLASS vs. OBJECT vs. ATTRIBUTES (COMPARISON TABLE IN COMMENTS) ---

# | Feature             | Class                              | Object (Instance)                       | Attributes (Instance Variables)             |
# |---------------------|------------------------------------|-----------------------------------------|---------------------------------------------|
# | Kya hai?            | Blueprint (naksha) ya khali form.  | Blueprint se banayi gayi asli cheez.    | Object ka apna personal data/details.       |
# | Real-life Example   | Car ka design / naksha             | Asli Car (Red Swift, White Swift)       | Car ki details (color = "Red", model = "VXI")|
# | Python Code         | class Student:                     | student1 = Student("Harry", "Gryffindor")| self.name = "Harry", self.house = "Gryffindor"|
# | Kitni baar banta?   | Sirf ek baar define hota hai.      | Ek class se jitne chahein bana sakte.   | Har naye object ki apni alag copy banti.   |
# | Change ka Asar      | Saare naye objects par asar padta. | Doosre object par koi asar nahi padta.  | Doosre object ka data change nahi hota.     |

'''

#----------------------------------------------------------------------------------------------------------------------
'''
# --- PYTHON METHODS NOTES (HINGLISH COMMENTS) ---

# 1. METHOD KYA HAI?
# - Class ke andar likhe gaye function ko 'Method' kehte hain.
# - Yeh object ko koi kaam (action) karne ki power deta hai (e.g., student.charm()).

# 2. FUNCTION vs. METHOD:
# - Function: Class ke bahar banta hai aur bina object ke call hota hai (e.g., print(), get_student()).
# - Method: Class ke andar banta hai aur object ke saath dot (.) lagakar call hota hai (e.g., student1.charm()).

# 3. 'self' PARAMETER KYUN ZAROORI HAI?
# - Har method ka pehla parameter 'self' hota hai.
# - Jab aap student1.charm() call karte hain, toh Python automatically 'student1' ko 'self' mein bhej deta hai,
#   taaki method ko pata rahe ki kis student ka data (self.name, self.house) use karna hai.

# 4. ACCESS KARNE KA TARIKA (Attributes vs. Methods):
# - Attribute (Data) access karne ke liye parentheses () NAHI lagte:  student1.name
# - Method (Action) call karne ke liye parentheses () LAGTE hain:    student1.charm()

# --- CODE EXAMPLE ---
class Student:
    # Special Method (Dunder Method): Object bante hi automatically chalta hai
    def __init__(self, name, house):
        self.name = name    # Attribute (Data)
        self.house = house  # Attribute (Data)

    # Custom Instance Method: Object ka apna action
    def charm(self):
        if self.house == "Gryffindor":
            return f"{self.name} casts Expecto Patronum! 🪄"
        return f"{self.name} casts a basic spell! ✨"

# Object banaya
student1 = Student("Harry", "Gryffindor")

# Method call kiya
print(student1.charm())  # Output: Harry casts Expecto Patronum! 🪄
'''

# ==========================================
# PYTHON __str__ METHOD - NOTES
# ==========================================

# 1. __str__ kya hota hai?
# - Yeh ek Dunder (Double Underscore) / Magic method hai.
# - Jab hum kisi object ko direct print() karte hain, toh default roop se
#   Python uska memory address dikhata hai (jaise: <__main__.Student object at 0x001...>).
# - Us memory address ki jagah ek saaf-suthra, human-readable text dikhane ke liye
#   hum class ke andar __str__ define karte hain.

# 2. Rules for __str__:
# - Isme 'self' parameter pass karna zaroori hai.
# - Yeh HAMESHA ek string (str) hi return karna chahiye (print nahi, return).

class Student:
    # Constructor: Object banate waqt data initialize karta hai
    def __init__(self, name, house):
        self.name = name
        self.house = house

    # __str__ method: Object ko string mein convert karne ke liye
    def __str__(self):
        # Yahan f-string ka use karke readable message return kar rahe hain
        return f"{self.name} from {self.house}"


# --- OBJECT CREATION & TESTING ---

# Student class ka ek object banaya
student1 = Student("Harry", "Gryffindor")

# Bina __str__ ke yeh line memory address print karti.
# Lekin __str__ hone ki wajah se ab yeh "Harry from Gryffindor" print karegi.
print(student1)

# str() function use karne par bhi __str__ hi call hota hai
info = str(student1)
print(info)  # Output: Harry from Gryffindor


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
    main()


# ==============================================================================
# PYTHON @PROPERTY REVISION NOTES 
# ==============================================================================

# 1. DEFINITION:
# @property ek built-in decorator hai jo kisi class ke method ko ek normal
# attribute (variable) ki tarah use karne deta hai.
# Iska main kaam 'Encapsulation' (data ko secure/validate karna) hai, taaki koi
# object banne ke baad usme galat (invalid) value assign na kar sake.

# 2. TEEN MAIN PARTS:
# - @property (Getter)       -> Value read/access karne ke liye (e.g., print(s.house))
# - @<name>.setter (Setter)  -> Value set/update karte waqt validation check karne ke liye
# - @<name>.deleter (Deleter)-> Attribute delete karte waqt action lene ke liye (del s.house)

# 3. IMPORTANT RULES AUR CONCEPTS:
# - Bina () ke call hota hai: Method hone ke baad bhi s.house() nahi, s.house likhte hain.
# - Infinite Loop (RecursionError) se bachna:
#   Getter/Setter ke andar agar 'self.house' use karenge toh woh baar-baar khud ko call
#   karega. Isliye actual data ko single underscore ('_house') mein store karte hain.
# - Single Underscore ('_') ka matlab:
#   Python mein '_house' ek convention (ishara) hai ki yeh variable "private" hai aur
#   ise bahar se direct change nahi karna chahiye.
# - Read-Only Property:
#   Agar sirf @property banayein aur @setter na banayein, toh woh attribute Read-Only
#   ban jata hai. Baad mein change karne par 'AttributeError' aata hai.
# - DRY Principle (Don't Repeat Yourself):
#   __init__ ke andar 'self.house = house' likhne se automatic @house.setter call hota hai,
#   isliye validation code do baar nahi likhna padta.

# ==============================================================================
# CODE EXAMPLE (GETTER, SETTER, READ-ONLY & DELETER)
# ==============================================================================

class Student:
    def __init__(self, name, house):
        # Yahan 'self.name' likhne se neeche wala @name.setter automatic chalega
        self.name = name
        
        # Yahan '_house' direct save kar rahe hain kyunki humne iska setter nahi banaya (Read-Only)
        self._house = house

    # --- GETTER & SETTER EXAMPLE ---
    @property  # Getter: Value read karne ke liye
    def name(self):
        return self._name

    @name.setter  # Setter: Value set ya change karte waqt validation ke liye
    def name(self, name):
        if not name:
            raise ValueError("Missing name")
        self._name = name  # Valid hone par private variable '_name' mein save karo

    # --- READ-ONLY & DELETER EXAMPLE ---
    @property  # Sirf Getter banaya hai, koi Setter nahi -> Yeh Read-Only ban gaya!
    def house(self):
        return self._house

    @house.deleter  # Deleter: Jab 'del student.house' chalega tab yeh execute hoga
    def house(self):
        print("House delete ho raha hai...")
        del self._house


# --- USAGE (KAISE KAAM KARTA HAI) ---
student = Student("Harry", "Gryffindor")

# 1. Reading values (Bina brackets () ke)
print(student.name)   # Output: Harry
print(student.house)  # Output: Gryffindor

# 2. Updating valid value (Setter chalega)
student.name = "Harry Potter"  # Valid hai, update ho jayega
# student.name = ""            # Error dega: ValueError: Missing name

# 3. Updating Read-Only property (Error aayega kyunki @house.setter nahi hai)
# student.house = "Slytherin"  # Error dega: AttributeError: property 'house' has no setter

# 4. Deleting property (Deleter chalega)
del student.house              # Output: House delete ho raha hai...

'''# ==============================================================================
# PYTHON GETTER & SETTER REVISION NOTES (HINGLISH)
# ==============================================================================

# 1. GETTER KYA HAI?
# - Yeh kisi attribute ki value ko bahar se 'read' (access) karne ke liye banta hai.
# - Iske upar '@property' decorator lagaya jata hai.
# - Yeh hamesha private variable (e.g., self._house) ki value return karta hai.

# 2. SETTER KYA HAI?
# - Yeh kisi attribute ki value ko 'set' ya 'update' karne ke liye banta hai.
# - Iske upar '@<attribute_name>.setter' decorator lagaya jata hai.
# - Isme hum validation (if-else checks) lagate hain taaki galat data save na ho.

# 3. FLOW KAISE KAAM KARTA HAI? (Step-by-Step)
# - Jab aap likhte hain: s.house = "Gryffindor"  --> Python automatic SETTER chalata hai.
# - Jab aap likhte hain: print(s.house)          --> Python automatic GETTER chalata hai.

# 4. GOLDEN RULE (Underscore '_' ka use):
# - Getter aur Setter ke andar hamesha 'self._house' (single underscore) use karein.
# - Agar galti se 'self.house = house' likh diya, toh Setter baar-baar khud ko hi
#   call karega aur 'RecursionError' (infinite loop) aa jayega.

# ==============================================================================
# REAL-WORLD CODE EXAMPLE (BANK ACCOUNT BALANCE)
# ==============================================================================

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        # Yahan 'self.balance' likhne se seedha neeche wala @balance.setter call hoga
        self.balance = balance

    # --- GETTER (Balance dekhne ke liye) ---
    @property
    def balance(self):
        print("-> Getter chala: Balance read ho raha hai...")
        return self._balance

    # --- SETTER (Balance set ya update karte waqt check lagane ke liye) ---
    @balance.setter
    def balance(self, amount):
        print("-> Setter chala: Amount check ho raha hai...")
        if amount < 0:
            raise ValueError("Balance negative (0 se kam) nahi ho sakta!")
        self._balance = amount  # Valid hone par '_balance' mein save karo


# --- CODE CHALA KAR DEKHTE HAIN ---

# 1. Naya account banaya (Yahan automatic Setter chalega)
acc = BankAccount("Rohan", 5000)

# 2. Balance read kiya (Yahan automatic Getter chalega)
print(acc.balance)  # Output: 5000

# 3. Balance update kiya valid value se (Setter chalega)
acc.balance = 8000  # Valid hai, update ho jayega
print(acc.balance)  # Output: 8000

# 4. Galat (negative) balance daalne ki koshish (Setter rok dega)
# acc.balance = -100  # Error: ValueError: Balance negative (0 se kam) nahi ho sakta!
'''
# ==============================================================================
# CS50P LECTURE 8: DAVID MALAN'S COMPLETE EXPLANATION ON GETTERS & SETTERS
# (Step-by-Step Story & Logic in Hinglish Comments)
# ==============================================================================

# ------------------------------------------------------------------------------
# STEP 1: PROBLEM KYA HAI? (THE VULNERABILITY)
# ------------------------------------------------------------------------------
# - David Malan kehte hain: "Abhi humne __init__ mein validation lagaya hai ki
#   agar house Gryffindor, Hufflepuff, Ravenclaw, ya Slytherin nahi hai toh
#   ValueError raise ho."
# - LEKIN ek loophole (kamzori) hai!
# - Agar main() function ke andar koi programmer student object banne ke BAAD
#   likh de:
#       student.house = "Number Four, Privet Drive"
# - Toh Python bina kisi error ke student ka house badal dega! Kyunki dot operator (.)
#   se koi bhi programmer direct object ke attribute ko overwrite kar sakta hai.
# - Isse humara __init__ wala validation bekar ho gaya.

# ------------------------------------------------------------------------------
# STEP 2: SOLUTION — PROPERTIES AUR DECORATORS (@)
# ------------------------------------------------------------------------------
# - David Malan introduce karte hain: "Is problem ko solve karne aur code ko
#   'harden' (mazboot) banane ke liye Python mein 'Properties' hoti hain."
# - Property ek aisa attribute hai jiske upar humara zyada control hota hai.
# - Ise banane ke liye Python mein 'Decorators' use hote hain, jo '@' symbol se
#   shuru hote hain (Decorator = ek function jo doosre function ka behavior badalta hai).

# ------------------------------------------------------------------------------
# STEP 3: GETTER AUR SETTER KAISE LIKHTE HAIN?
# ------------------------------------------------------------------------------
# - David Malan kehte hain: "Hum do functions banayenge—ek value nikalne ke liye
#   (Getter) aur ek value set karne ke liye (Setter)."
# - 1. GETTER (@property):
#      Yeh function kisi attribute ki value ko bahar return (get) karta hai.
# - 2. SETTER (@house.setter):
#      Yeh function tab automatic chalta hai jab bhi koi 'student.house = ...'
#      likh kar value set ya change karne ki koshish karta hai.
# - David ka khaas point: "Python itna smart hai ki jab woh code mein
#   'student.house = ...' (equals sign) dekhta hai, toh woh direct variable mein
#   value nahi daalta, balki automatic @house.setter function ko call karta hai!"

# ------------------------------------------------------------------------------
# STEP 4: UNDERSCORE ('_house') KYUN LAGAYA? (COLLISION SE BACHNA)
# ------------------------------------------------------------------------------
# - Lecture mein ek bug/error aata hai:
#   Agar function ka naam bhi 'house' hai aur instance variable ka naam bhi
#   'self.house' hai, toh dono aapas mein takra (collide) jate hain!
# - Agar setter ke andar 'self.house = house' likhenge, toh woh baar-baar khud
#   setter ko hi call karta rahega (infinite loop / RecursionError).
# - David Malan samjhate hain: "Isliye convention ke mutabik hum actual instance
#   variable ke aage ek single underscore lagate hain: 'self._house'."
# - Getter aur Setter ka naam 'house' (bina underscore) rahega, aur andar data
#   '_house' (underscore ke saath) mein store hoga.

# ------------------------------------------------------------------------------
# STEP 5: __init__ KO CLEAN KARNA (NO DUPLICATE CODE)
# ------------------------------------------------------------------------------
# - Pehle __init__ ke andar bhi 'if house not in [...]' likha tha aur @house.setter
#   ke andar bhi wahi check likha tha.
# - David Malan kehte hain: "Humein apna validation code repeat karne ki zaroorat
#   nahi hai!"
# - __init__ ke andar hum seedha likhenge:
#       self.house = house  (bina underscore ke!)
# - Isse object bante waqt bhi automatic @house.setter hi call hoga aur validation
#   check ho jayega. Same cheez hum 'name' ke liye bhi karenge (@property aur @name.setter).

# ------------------------------------------------------------------------------
# STEP 6: HONOR SYSTEM (PYTHON MEIN PRIVATE KUCH NAHI HOTA)
# ------------------------------------------------------------------------------
# - Lecture ke end mein David Malan ek zaroori baat batate hain:
# - Java ya C++ jaise languages mein 'private' keyword hota hai jo variables ko
#   poori tarah lock kar deta hai.
# - Lekin Python mein koi bhi cheez truly private nahi hoti. Python 'Honor System'
#   (bharose) par chalta hai:
#   "Hum sab consenting adults hain."
# - Agar koi variable '_house' (ek underscore) ya '__house' (do underscore) se
#   shuru hota hai, toh uska matlab hai: "Please isko direct touch mat karo, yeh
#   private hai." Agar koi phir bhi zabardasti 'student._house = "Privet Drive"'
#   likhega, toh Python rokega nahi, par woh programming ethics ke khilaf hoga.

# ==============================================================================
# FINAL CODE JO DAVID MALAN NE LECTURE MEIN LIKHA
# ==============================================================================

class Student:
    def __init__(self, name, house):
        # Yahan setter automatic call honge (validation ke liye)
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

    # --- NAME: GETTER & SETTER ---
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:
            raise ValueError("Missing name")
        self._name = name

    # --- HOUSE: GETTER & SETTER ---
    @property
    def house(self):
        return self._house

    @house.setter
    def house(self, house):
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self._house = house


def main():
    student = get_student()
    # Ab agar koi neeche wali line chalayega toh @house.setter ValueError dega:
    # student.house = "Number Four, Privet Drive"
    print(student)


def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)


if __name__ == "__main__":
    main()



# ==============================================================================
# PYTHON DECORATORS REVISION NOTES 
# ==============================================================================

# 1. DEFINITION (DECORATOR KYA HAI?):
# Decorator ek aisa function hai jo ek function ko input (argument) ke roop mein
# leta hai, usme kuch extra functionality add karta hai, aur ek naya (modified)
# function return karta hai.
# Iska symbol '@' (at-sign) hota hai, jise function ke just upar likhte hain.

# 2. REAL-LIFE EXAMPLE SE SAMJHEIN:
# Maan lijiye aapke paas ek plain gift hai (Original Function).
# Aap us par gift-wrapping paper aur ribbon lagate hain (Decorator).
# Andar ka gift wahi rehta hai, bas bahar se uska look aur presentation badal jata hai!

# ==============================================================================
# 3. APNA KHUD KA CUSTOM DECORATOR KAISE BANATE HAIN?
# ==============================================================================

# Yeh humara decorator function hai
def my_decorator(func):
    # 'wrapper' ek inner function hai jo original function ke aage-peeche kaam karega
    def wrapper():
        print("1. Function chalne se PEHLE kuch kaam (e.g., Login check)")
        func()  # Original function ko call karna
        print("2. Function chalne ke BAAD kuch kaam (e.g., Log save karna)")
    return wrapper  # Wrapper function ko return karna (bina brackets ke)


# '@' symbol lagane ka matlab hai: say_hello = my_decorator(say_hello)
@my_decorator
def say_hello():
    print("Hello, Harry!")


# Jab hum say_hello() call karenge, toh automatic wrapper chalega:
say_hello()
# Output:
# 1. Function chalne se PEHLE kuch kaam (e.g., Login check)
# Hello, Harry!
# 2. Function chalne ke BAAD kuch kaam (e.g., Log save karna)


# ==============================================================================
# 4. CS50P KE 3 MOST IMPORTANT BUILT-IN DECORATORS (OOP)
# ==============================================================================

class Student:
    school = "Hogwarts"  # Class variable (sabhi students ke liye common)

    def __init__(self, name):
        self.name = name

    # (A) @property -> Method ko ek variable/attribute bana deta hai (Getter)
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Missing name")
        self._name = value

    # (B) @classmethod -> Yeh method object ('self') ke bajaye poori class ('cls')
    # se juda hota hai. Ise bina object banaye direct Class ke naam se call karte hain.
    @classmethod
    def get_school(cls):
        return f"School name is {cls.school}"

    # (C) @staticmethod -> Ek normal function jo class ke andar rakha hai,
    # lekin ise na 'self' chahiye aur na 'cls'. Yeh bas utility kaam karta hai.
    @staticmethod
    def is_wizard():
        return True


# --- BUILT-IN DECORATORS KA USAGE ---
print(Student.get_school())  # Bina object banaye call hua -> School name is Hogwarts
print(Student.is_wizard())   # Output: True

s = Student("Hermione")
print(s.name)                # @property ki wajah se bina () ke call hua -> Hermione


# ==============================================================================
# CS50P LECTURE 8: 'class int' & TYPES IN PYTHON (REVISION NOTES)
# ==============================================================================

# 1. 'class int' KYA HAI?
# - Jab hum Python mein 'int' use karte hain, toh hum asal mein Python ki ek
#   built-in class 'int' ka istemal kar rahe hote hain.
# - Jab aap likhte hain: x = 50
#   Toh '50' asal mein 'class int' ka ek OBJECT (instance) hai!
# - Jab aap type(50) print karte hain, toh output aata hai: <class 'int'>
#   Iska matlab hi yeh hai ki 50 ek object hai jo 'int' naam ki class se bana hai.

# 2. int() FUNCTION ASAL MEIN CONSTRUCTOR HAI!
# - Jab hum type conversion ke liye int("50") likhte hain, toh hum koi normal
#   function nahi chala rahe, balki hum 'class int' ka CONSTRUCTOR (__init__)
#   call kar rahe hote hain!
# - Yeh bilkul waisa hi hai jaise humne apni class ke liye Student() likha tha:
#       Student("Harry", "Gryffindor")  --> 'Student' class ka object banata hai
#       int("50")                       --> 'int' class ka object banata hai (50)

# 3. OFFICIAL SYNTAX (CS50P LECTURE 8 MEIN DIKHAYA GAYA):
#   class int(x, base=10)
# - 'x'   : Woh value (jaise string "50" ya float 50.5) jise integer banana hai.
#           Agar kuch pass na karein int(), toh default 0 banta hai.
# - 'base': Number system ka base (default 10 hota hai, yani decimal numbers 0-9).
#           Aap binary (base=2) ya hexadecimal (base=16) ko bhi int mein badal sakte hain!

# 4. BUILT-IN CLASSES KE METHODS (DOT OPERATOR):
# - Kyunki har number 'class int' ka object hai, isliye uske paas apne built-in
#   methods bhi hote hain (bilkul student.charm() ki tarah).

# ==============================================================================
# CODE EXAMPLES (CHALA KAR DEKHNE KE LIYE)
# ==============================================================================

# Example 1: Type check karna (<class 'int'> dikhega)
print(type(50))         # Output: <class 'int'>

# Example 2: Constructor ki tarah use karna
num1 = int()            # Default value 0 banegi
num2 = int("100")       # String "100" se int object 100 banega
num3 = int("101", 2)    # Binary "101" (base=2) ko decimal 5 mein badlega!

print(num1, num2, num3) # Output: 0 100 5

# Example 3: Baaki data types bhi classes hi hain!
print(type("Hello"))    # Output: <class 'str'>   ('str' class ka object)
print(type([1, 2, 3]))  # Output: <class 'list'>  ('list' class ka object)
print(type({"a": 1}))   # Output: <class 'dict'>  ('dict' class ka object)

# Example 4: String class ka built-in method call karna
name = "harry"
print(name.capitalize()) # 'str' class ka method -> Output: Harry

# ==============================================================================
# CS50P LECTURE 8: 'class str' IN PYTHON REVISION NOTES)
# ==============================================================================

# 1. 'class str' KYA HAI?
# - Jab hum Python mein text likhte hain (e.g., "Harry"), toh woh peeche se
#   'str' class ka ek OBJECT hota hai.
# - type("Harry") karne par <class 'str'> aata hai.

# 2. str() BHI EK CONSTRUCTOR HAI!
# - Jab hum str(50) likhte hain, toh hum 'str' class ka constructor call kar
#   rahe hote hain jo int object 50 ko text object "50" mein badal deta hai.
# - Agar bina argument ke str() likhein, toh empty string "" banti hai.

# 3. OFFICIAL SYNTAX (CONCEPTUAL):
#   class str(object='')
# - 'object': Jo bhi value (int, float, list, etc.) text mein convert karni ho.

# 4. IMMUTABILITY (SABSE ZAROORI RULE):
# - Python mein 'str' objects IMMUTABLE hote hain (unhe in-place change nahi
#   kar sakte).
# - Isliye name.strip() ya name.replace() original string ko nahi badalte,
#   balki ek NAYA str object return karte hain.

# 5. DOT OPERATOR AUR METHODS:
# - Kyunki text ek object hai, isliye hum uspe methods chala sakte hain:
#   e.g., s.strip(), s.title(), s.split(), s.endswith(".py")

# ==============================================================================
# CODE EXAMPLES (COPY-PASTE & RUN)
# ==============================================================================

# Example 1: Type check karna
text = "  harry potter  "
print(type(text))          # Output: <class 'str'>

# Example 2: Constructor se object banana
s_empty = str()            # ""
s_from_int = str(2027)     # "2027"
print(repr(s_empty), s_from_int)

# Example 3: Built-in str methods (naya string return karte hain)
clean = text.strip().title()
print(clean)               # Output: Harry Potter
print(text)                # Original abhi bhi wahi hai: "  harry potter  "

# Example 4: String slicing (immutable hone ki wajah se new string banti hai)
print(clean[:5])           # Output: Harry

'''Python mein list ek built-in mutable class (class list) hai jo ordered items ka collection store karti hai, jise
aap [1, 2, 3] ya list() constructor se bana sakte hain.
Mutable hone ki wajah se aap iske objects ko banne ke baad bhi .append(), .remove(), ya indexing ke zariye directly 
modify kar sakte hain.

Python mein dict ek built-in mutable class (class dict) hai jo data ko unique key: value pairs mein store karti hai,
jise {} ya dict() constructor se banaya jata hai.
Iske objects mein aap keys ke zariye fast lookup kar sakte hain aur banne ke baad bhi naye pairs add, update, ya 
delete kar sakte hain.'''

# ==================== DEFINITION ====================
# @classmethod kya hai?
# - `@classmethod` ek built-in Python decorator hai jo kisi function ko class method banata hai.
# - Ye method kisi single object (instance) ke bajaye poori class se juda hota hai.
# - Isme pehla parameter `self` ki jagah `cls` hota hai, jo automatically class ko refer karta hai.
# - Ise bina object banaye direct `ClassName.method()` se call kiya ja sakta hai.
# ====================================================


class Student:
    school = "ABC School"  # Class variable: sab objects ke liye common

    def __init__(self, name, house):
        self.name = name    # Instance variable: har object ka apna data
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

    @classmethod
    def get(cls):
        # User se input leke yahin se `Student` ka naya object banake return karega
        # Pehle object banane ki zaroorat nahi padti
        name = input("Name: ").strip()
        house = input("House: ").strip()
        return cls(name, house)  # `Student(name, house)` ke barabar hai

    @classmethod
    def change_school(cls, new_school):
        # Class-level variable ko modify karne ke liye bhi `@classmethod` use hota hai
        cls.school = new_school


# Usage examples:
# 1. Direct class se call karke object banana
student = Student.get()
print(student)

# 2. Class variable update karna
Student.change_school("Hogwarts")
print(Student.school)  # Output: Hogwarts

# Key Difference (Quick Revision):
# - Instance method (`self`) -> sirf ek object ka data access/modify karta hai
# - Class method (`cls`)     -> poori class ka data access/modify karta hai aur naye objects bana sakta hai

# ==================== DEFINITION (CS50P Lecture 8) ====================
# @classmethod kya hai?
# - `@classmethod` ek decorator hai jo kisi method ko single object (instance) ke bajaye
#   poori class se jodta hai.
# - Jab humein bina object banaye (`hat = Hat()` kiye bina) class ka koi kaam chalana ho,
#   ya class ke andar hi naya object banake return karna ho, tab `@classmethod` use karte hain.
# - Isme `self` ki jagah `cls` pehla parameter hota hai, jo poori class ko refer karta hai.
# ======================================================================


# -------------------- EXAMPLE 1: Hat Class (Singleton Concept) --------------------
# CS50P Logic: Duniya mein sirf ek hi Sorting Hat hai, isliye baar-baar `hat = Hat()`
# karke naye objects banane ka koi sense nahi banta.

import random


class Hat:
    # Class Variable: ye kisi ek object ka nahi, poori `Hat` class ka common data hai
    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]

    # Yahan `__init__` ki zaroorat nahi hai kyunki hum koi instance/object nahi bana rahe
    @classmethod
    def sort(cls, name):
        # `cls.houses` use karke class variable ko access kiya gaya hai (`self.houses` nahi)
        print(name, "is in", random.choice(cls.houses))


# Bina object banaye direct Class ke naam (`Hat`) se method call karna:
Hat.sort("Harry")


# -------------------- EXAMPLE 2: Student.get() (Factory Method) --------------------
# CS50P Logic: Pehle `get_student()` function class ke bahar tha.
# OOP design clean rakhne ke liye use `Student` class ke andar `@classmethod` banaya gaya,
# taaki `Student` se juda saara logic ek hi jagah (encapsulated) rahe.

class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

    @classmethod
    def get(cls):
        # User se input yahin class ke andar liya jayega
        name = input("Name: ")
        house = input("House: ")
        # `cls(name, house)` ka matlab hai `Student(name, house)` -> naya object banake return karna
        # Isse caller ko pehle empty Student object banane ki zaroorat nahi padti
        return cls(name, house)


def main():
    # Direct `Student.get()` call karke object banaya
    student = Student.get()
    print(student)


if __name__ == "__main__":
    main()


# ==================== QUICK REVISION POINTS ====================
# 1. `self` -> current object (instance) ko refer karta hai (e.g., `student.name`)
# 2. `cls`  -> poori class ko refer karta hai (e.g., `cls.houses` ya `cls(name, house)`)
# 3. `Hat.sort("Harry")` -> Jab sirf ek hi entity ho (no instantiation needed)
# 4. `Student.get()`     -> Jab class ke andar se hi object create karke return karna ho

# ==================== DEFINITION (@staticmethod) ====================
# @staticmethod kya hai?
# - `@staticmethod` ek built-in decorator hai jo class ke andar ek normal/utility function banata hai.
# - Ye na toh kisi object (`self`) se juda hota hai, aur na hi class (`cls`) ke data se.
# - Isme pehla parameter `self` ya `cls` NAHI hota — sirf wahi normal arguments aate hain jo aap pass karte ho.
# - Ise class ke andar isliye rakha jata hai kyunki iska kaam logically us class se related hota hai
#   (code organization ke liye), bina object banaye `ClassName.method()` se call kiya ja sakta hai.
# ====================================================================


# -------------------- EXAMPLE (CS50P Style) --------------------
class Student:
    def __init__(self, name, house):
        # Object banate waqt static method se house validate kar sakte hain
        if not Student.is_valid_house(house):
            raise ValueError("Invalid house")
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

    @classmethod
    def get(cls):
        # `@classmethod` ko `cls` chahiye kyunki ye naya `Student` object banake return karta hai
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)

    @staticmethod
    def is_valid_house(house):
        # Dhyan do: yahan na `self` hai na `cls`!
        # Ye sirf check karta hai ki diya gaya `house` valid list mein hai ya nahi
        return house in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]


# Usage examples:
# 1. Direct class ke naam se utility check karna (bina Student object banaye)
print(Student.is_valid_house("Gryffindor"))  # Output: True
print(Student.is_valid_house("Durmstrang"))  # Output: False

# 2. Normal object creation (jisme andar `@staticmethod` validation ke liye use hua)
student = Student("Harry", "Gryffindor")
print(student)


# ==================== 3 METHODS COMPARISON (QUICK REVISION) ====================
# 1. Instance Method  -> `def func(self):`
#    - Specific object (`self`) ka data read/modify karta hai.
#    - Call: `student.func()`
#
# 2. Class Method     -> `@classmethod` + `def func(cls):`
#    - Poori class (`cls`) se juda hota hai; class variables access karta hai ya naya object banata hai.
#    - Call: `Student.get()`
#
# 3. Static Method    -> `@staticmethod` + `def func(arg):`
#    - Na `self` chahiye, na `cls` — sirf ek helper/utility function jo logically class ke andar rakha hai.
#    - Call: `Student.is_valid_house("Gryffindor")`
# ==============================================================================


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

# ==================== BASEEXCEPTION CONCEPT (CS50P Lecture 8) ====================
# CS50P Lecture 8 mein Inheritance padhate waqt David Malan batate hain ki Python ke
# built-in errors (exceptions) bhi ek Inheritance Hierarchy follow karte hain!
#
# Sabse upar (Root Parent Class) hoti hai: `BaseException`
# Uske neeche aati hai: `Exception`
# Aur `Exception` ke neeche aate hain saare common errors (ValueError, TypeError, etc.)
# =================================================================================


# -------------------- PYTHON EXCEPTION HIERARCHY (TREE) --------------------
# BaseException                  <-- Sabse badi Parent class (Root of all exceptions)
#  ├── SystemExit                <-- Jab `sys.exit()` call hota hai
#  ├── KeyboardInterrupt         <-- Jab user Ctrl+C dabata hai
#  ├── GeneratorExit
#  └── Exception                 <-- Saare normal runtime errors ki Parent class
#       ├── ArithmeticError
#       │    └── ZeroDivisionError
#       ├── LookupError
#       │    ├── IndexError
#       │    └── KeyError
#       ├── TypeError
#       └── ValueError
# ---------------------------------------------------------------------------


# -------------------- YE CONCEPT KYUN IMPORTANT HAI? --------------------
# 1. Jab aap `except ValueError:` likhte hain, toh sirf `ValueError` catch hota hai.
# 2. Jab aap `except Exception:` likhte hain, toh uske saare child classes (ValueError,
#    TypeError, ZeroDivisionError, etc.) automatically catch ho jaate hain kyunki wo
#    `Exception` se inherit karte hain!
# 3. Lekin `except Exception:` likhne se `KeyboardInterrupt` (Ctrl+C) aur `SystemExit`
#    catch NAHI hote — aur yehi sahi behavior hai, taaki program ko Ctrl+C se roka ja sake.
# 4. Agar galti se `except BaseException:` likh diya, toh Ctrl+C (`KeyboardInterrupt`) aur
#    `sys.exit()` bhi catch ho jayenge, jisse program rokna mushkil ho sakta hai!


# -------------------- CODE EXAMPLE --------------------
try:
    x = int(input("Enter a number: "))
    print(10 / x)
except ValueError:
    # Specific child exception catch karna (Best Practice)
    print("Please valid integer daalein.")
except ZeroDivisionError:
    # Doosra specific child exception
    print("Zero se divide nahi kar sakte.")
except Exception as e:
    # Agar upar wale dono ke alawa koi aur runtime error aaye, toh parent `Exception` pakad lega
    print("Koi aur error aaya:", e)


# -------------------- CUSTOM EXCEPTION BANANA (INHERITANCE USE) --------------------
# Aap khud ki custom error class bhi `Exception` se inherit karke bana sakte hain:
class InvalidHouseError(Exception):
    pass


# ==================== QUICK REVISION SUMMARY ====================
# - `BaseException` -> Sabhi exceptions ki top-most parent class hai.
# - `Exception`     -> Normal program errors ki parent class (`BaseException` ka child).
# - Rule of Thumb   -> Catch karte waqt specific error (e.g., `ValueError`) ya `Exception`
#                      use karein, `BaseException` kabhi directly catch na karein.
# =================================================================

# ==================== DEFINITION (Operator Overloading - CS50P Lecture 8) ====================
# Operator Overloading kya hai?
# - Python mein operators (jaise `+`, `-`, `*`, `==`) ka behavior alag-alag data types
#   ke liye alag hota hai (jaise `2 + 3 = 5`, lekin `"Hi " + "All" = "Hi All"`).
# - Jab hum apni custom class ke objects par `+` (ya koi aur operator) use karna chahte hain,
#   toh humein us operator ke peeche chalne wale special "dunder" method (jaise `__add__`)
#   ko apni class mein define karna padta hai. Isi ko Operator Overloading kehte hain.
# =============================================================================================


# -------------------- CS50P EXAMPLE: Vault Class (`__add__`) --------------------
# Harry Potter Wizarding Currency:
# 1 Galleon = 17 Sickles, 1 Sickle = 29 Knuts

class Vault:
    def __init__(self, galleons=0, sickles=0, knuts=0):
        # Default values `0` hain, agar koi argument pass na ho
        self.galleons = galleons
        self.sickles = sickles
        self.knuts = knuts

    def __str__(self):
        # Object ko readable string format mein print karne ke liye
        return f"{self.galleons} Galleons, {self.sickles} Sickles, {self.knuts} Knuts"

    def __add__(self, other):
        # Jab Python `potter + weasley` dekhta hai, toh wo `potter.__add__(weasley)` call karta hai
        # `self`  -> left side wala object (`potter`)
        # `other` -> right side wala object (`weasley`)
        galleons = self.galleons + other.galleons
        sickles = self.sickles + other.sickles
        knuts = self.knuts + other.knuts

        # Dono vaults ke coins jodkar ek NAYA `Vault` object return karte hain
        return Vault(galleons, sickles, knuts)


# -------------------- USAGE EXAMPLES --------------------
potter = Vault(100, 50, 25)
print("Potter:", potter)

weasley = Vault(25, 50, 100)
print("Weasley:", weasley)

# Bina `__add__` ke `potter + weasley` karne par `TypeError: unsupported operand type(s) for +` aata!
# `__add__` define karne ke baad `+` operator seamlessly kaam karta hai:
total = potter + weasley
print("Total:", total)  # Output: 125 Galleons, 100 Sickles, 125 Knuts


# -------------------- OTHER COMMON OPERATOR DUNDER METHODS --------------------
# `__sub__(self, other)` -> `-` (Subtraction)
# `__mul__(self, other)` -> `*` (Multiplication)
# `__eq__(self, other)`  -> `==` (Equality check)
# `__lt__(self, other)`  -> `<` (Less than comparison)


# ==================== QUICK REVISION SUMMARY ====================
# 1. `a + b` actually calls `a.__add__(b)` behind the scenes.
# 2. `self` left operand hota hai (`potter`) aur `other` right operand (`weasley`).
# 3. `__add__` ko modify karne ke bajaye ek naya object (`Vault(...)`) return karna chahiye.
# =================================================================

