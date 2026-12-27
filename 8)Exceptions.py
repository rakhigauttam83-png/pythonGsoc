'''-----------------------------------------------------------------------------------------------------------------
Exception handling in Python is a safety net that catches runtime errors so your program can respond gracefully 
instead of crashing.
Normally, when Python hits an unexpected problem while running (like dividing by zero or a user typing letters 
instead of a number), it stops immediately and shows an ugly error message. Exception handling lets you plan for 
those mistakes.
-----------------------------------------------------------------------------------------------------------------
In Python, try and except are used together as a safety mechanism to handle runtime errors and prevent your program 
from crashing unexpectedly. When you write code inside a try block, Python executes it normally; if no errors occur,
it completely ignores the except block and continues running the rest of your program. However, the moment a risky 
line inside try fails—such as converting invalid text into an integer or dividing by zero—Python immediately stops 
executing the remaining lines in try and jumps straight to the matching except block to run your backup code. By 
specifying exact error types like ValueError or ZeroDivisionError, you can catch specific mistakes cleanly and show 
helpful messages to the user instead of letting the program break.
-------------------------------------------------------------------------------------------------------------------

try:
    # Risky code that might raise an exception
    ...
except SpecificError:
    # Runs if SpecificError occurs inside try
    ...
except (ErrorA, ErrorB) as err:
    # Runs if either ErrorA or ErrorB occurs; err holds the message
    ...
except Exception as err:
    # Broad fallback for most other exceptions
    ...
else:
    # Runs only if try finished with NO exceptions
    ...
finally:
    # Always runs at the end (success, caught error, or uncaught error)
    ...
----------------------------------------------------------------------------------------------------------------------
'''

try:
    x=int(input("what's x?"))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")

'''-----------------------------------------------------------------------------------------------------------------
Is code mein agar user "cat" jaisa galat text enter karta hai, toh line 6 par NameError aata hai kyunki x ko koi 
value assign hone se pehle hi int() conversion fail ho jaata hai. Bhale hi except ValueError: block invalid input 
error ko catch karke message print kar deta hai, lekin memory mein x variable kabhi banta hi nahi hai. Jab Python 
try-except block ke bahar print(f"x is {x}") par aata hai, toh woh ek aise variable ko padhne ki koshish karta hai 
jo exist hi nahi karta, aur program NameError: name 'x' is not defined ke saath crash ho jaata hai. Aap ise print 
statement ko else: block ke andar rakh kar aasani se fix kar sakte hain, taaki woh tabhi chale jab try block bina 
kisi error ke successfully complete ho.

try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")

print(f"x is {x}")
------------------------------------------------------------------------------------------------------------------'''

#----- else - In Python exception handling, the else keyword defines a block of code that runs only if the try block
#  finishes without raising any exceptions.------------
'''try:
    x = int(input("What's x? "))
except ValueError:
    print("x is not an integer")
else:
    print(f"x is {x}")
'''

# we can write this as :-
while True:
    try:
        x = int(input("What's x? "))
        # can write break here also but for that we need to delete the else block
    except ValueError:
        print("x is not an integer")
    else:
        break
print(f"x is {x}")

'''----------------------------------------------------------------------------------------------------------------
Python mein return ek while True loop ke andar break ki tarah hi kaam kar sakta hai, bas shart yeh hai ki loop kisi 
function (def) ke andar likha ho. Jahan break sirf loop ko rokta hai aur loop ke baad wala code chalata rehta hai, 
wahin return loop aur poore function dono ko turant band (exit) kar deta hai aur value wapas bhej deta hai. Isliye 
try-except ke saath input validate karne ke liye return ek bahut clean tareeka hai: agar galat input aata hai toh 
except error pakad leta hai aur loop dobara chalta hai, aur jaise hi sahi input milta hai, return turant infinite 
loop se bahar nikal aata hai. (Note: Function ke bahar return use karne par SyntaxError aata hai.)

def get_int():
    while True:
        try:
            return int(input("What's x? "))  # Exits loop & function on valid input
        except ValueError:
            print("x is not an integer")

x = get_int()
print(f"x is {x}")

-------------------------------------------------------------------------------------------------------------------
'''

'''--------------------------------------------------------------------------------------------------------------
The pass keyword in Python is a "do nothing" placeholder statement used when syntax requires an indented block of 
code, but you don't want anything to happen.
In exception handling, putting pass inside an except block catches the error silently—without printing an error 
message or crashing—so the program simply moves on (or repeats the loop).

def get_int():
    while True:
        try:
            return int(input("What's x? "))
        except ValueError:
            pass  # Catches the error silently and restarts the loop

x = get_int()
print(f"x is {x}")
-----------------------------------------------------------------------------------------------------------------

The finally keyword in Python defines a cleanup block that always runs at the very end of a try-except statement, 
no matter what happened before it.
Whether the try block succeeded, raised a caught error, raised an uncaught error, or even hit a return or break 
statement, Python guarantees that finally will execute before leaving.

try:
    x = int(input("What's x? "))
    print(f"x is {x}")
except ValueError:
    print("x is not an integer")
finally:
    print("Execution finished!")  # Always runs, whether input was valid or not
---------------------------------------------------------------------------------------------------------------------
'''

def main():
    x = get_int("What's x? ")
    print(f"x is {x}")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()

'''---------------------------------------------------------------------------------------------------------------
Is code mein main() (caller) get_int("What's x? ") (callee) ko call karta hai aur "What's x? " string ko prompt 
parameter ke roop mein bhejta hai, jisse get_int function ko kisi bhi custom message ke saath reuse kiya ja sakta 
hai. get_int(prompt) ke andar ek while True infinite loop laga hai jo try block mein user se input lekar use int() 
mein badalne ki koshish karta hai. Agar user koi galat text (jaise "cat") enter karta hai, toh ValueError aata hai 
jise except ValueError: catch karta hai aur pass keyword ki madad se bina koi error message dikhaye chupchap 
(silently) loop ko dobara chala kar phir se input maangta hai. Jaise hi user ek valid integer daalta hai, return 
statement turant loop aur function dono se bahar nikal kar us value ko main() ke x variable mein wapas bhej deta 
hai, aur main() final result print kar deta hai.
---------------------------------------------------------------------------------------------------------------

########### RAISE EXCEPTION ##############
The raise keyword in Python lets you manually trigger (throw) an exception on purpose when a condition in your code 
violates your own rules, even if Python itself wouldn't normally consider it an error.

--------------------------------------------------------------------------------------------------------------'''

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print(f"Age set to {age}")

try:
    a=int(input('enter the age :- '))
    set_age(a)
except ValueError as e:
    print(f"Caught error: {e}")


'''
Is code mein set_age(age) function ke andar raise keyword ka use karke apna khud ka validation rule lagaya gaya hai,
kyunki Python ke liye -5 ek normal integer hai aur woh apne aap koi error nahi dega. Jab try block ke andar 
set_age(-5) call hota hai, toh if age < 0: condition sach (True) ho jaati hai aur raise ValueError("Age cannot be 
negative!") turant function ko rok kar ek custom error message ke saath ValueError throw kar deta hai. Yeh error 
set_age se nikal kar bahar try block mein aata hai, jahan except ValueError as e: use catch kar leta hai aur hamare 
custom message ko e variable mein store karke Caught error: Age cannot be negative! print kar deta hai—jisse program
crash hone se bach jaata hai.
'''
