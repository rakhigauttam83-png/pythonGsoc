'''
----- Conditional statements in Python are decision-making blocks that execute different code depending on whether a 
specified condition evaluates to True or False.-------

'''

x=int(input("enter the number 1 :- "))
y=int(input("enter the second number :- "))

'''------------------------------------------------------------------------------------------------------------------
if x<y:
    print("x is less than y")

if x>y:
    print("x is greater than y")

if x==y:
    print("both are equal")'''

"""
We use elif instead of multiple if statements because elif links conditions into a single mutually exclusive chain,
stopping as soon as one condition is True, whereas multiple if statements check every condition independently.
----------------------------------------------------------------------------------------------------------------------"""

if x<y:
    print("x is less than y")
elif x>y:
    print("x is greater than y")

else:
    print("both are equal")

'''
The work of else in Python is to act as a default fallback block that runs only when all preceding if and elif 
conditions are False
'''

''' we can use logical operator with them you know : or,and,not'''

def main():
    a=int(input("enter the number:- "))
    even(a)

def even(c):
    if c%2==0:
        print("number is even")
    else:
        print("number is odd")

main()


''' we can also do this code like that with the return of boolean value:--'''

def Main():
    h=int(input("what is h?"))
    if is_even(h):
        print("even")
    else:
        print("odd")


def is_even(n):
    '''if n%2==0:
        return True
    else:
        return False
        
----Python mein Ternary Operator (jise Conditional Expression bhi kehte hain) if-else statement ko 
    ek hi line mein likhne ka shortcut hai.------------------------------'''
    return True if n%2==0 else False

Main()

'''
Dono codes ka main difference return aur print ke use mein hai. Pehle code mein is_even(n) function number check
karke True ya False return (wapas) karta hai, aur us result ke basis par Main() decide karta hai ki kya print karna
hai—is wajah se is_even() ko aap aage kisi aur if condition mein bhi dobara use kar sakte ho, halanki is code mein
last line mein Main() call missing hone ki wajah se yeh abhi run nahi hoga. Dusre code mein even(c) function kuch 
return karne ke bajaye khud hi seedha screen par answer print kar deta hai aur last mein main() call hone ki wajah 
se turant run hota hai, lekin aap ise kisi bade logic mein condition check karne ke liye reuse nahi kar sakte.
'''


'''  we can also do this same code like that

def is_even(n):
    return n%2==0

--Yeh bilkul sahi aur sabse best tareeka hai Python mein kisi number ko even check karne ka. Is code mein n % 2 == 0
ek comparison expression hai jo n ko 2 se divide karne par bachne wale remainder ko 0 se compare karta hai aur 
seedha boolean result (True ya False) banata hai. Is wajah se aapko alag se if-else block ya ternary operator 
(True if ... else False) likhne ki zaroorat nahi padti—return keyword seedha us True ya False result ko wapas bhej 
deta hai, jisse code chhota, fast aur professional banta hai.----
'''

########## MATCH #############

'''
Python mein match-case (jo Python 3.10 mein aaya tha) ek clean tareeka hai kisi ek variable ki value ko alag-alag 
options se compare karne ka—bilkul doosri languages ke switch-case jaisa. Jab aapko ek hi variable par bahut saare
if-elif-else lagane pad rahe hon, toh match-case code ko zyada readable banata hai.
'''

name=input("enter the name please:- ")
match name:
    case 'harry':
        print("grifndor")
    case 'hermoine':
        print("grifndor")
    case 'ron':
        print("door house")
    case _: # default like if not even a single case is matching then use this
        print("who")

''' we can also do 
----------- case 'harry' | 'hermoine':   ----------
'''