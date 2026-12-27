x=int(input("enter the first number "))
y=int(input("enter second number "))

"""
if i do x=input("enter the no ") and same with y=input(enter the second no), lets say after running i gave the input
x=2,y=6 then the ans will be 26 rather the 8 WHY? ------
This happens because Python's input() function always treats user input as text (a string), even when you type numbers.
When you use the + operator on two strings, Python glues them together (concatenation) instead of doing math:
• "2" + "6" becomes "26"

now for this you can also do z=int(x)+int(y) that is the same thing written above
"""

print("the sum is :", x+y)

''' we can also do ----
---print(int(input("enter the first number "))+int(input("enter second number ")))----
if we want to write the code in less lines 

# now for floating valuse we can do :
# number=float(input("number"))

we also have the documantation :-
docs.python.org/3/library/functions.html#round
-----round(number, ndigits=None)-------

----In Python, using f"{z:,}" inside an f-string formats a number by adding commas as thousands separators. 
    The colon (:) introduces the formatting rule, and the comma (,) tells Python to place a separator after every 
    three digits from the right. For example, if z = 1000, running print(f"{z:,}") will output 1,000, making large 
    numbers much easier to read.-----

----Python mein f"{z:.2f}" ka matlab hai ki variable z ke number ko round karke decimal (point) ke baad sirf 2 digits
    tak dikhana. (Aapke code ke end mein jo ) hai, woh kisi function ka closing bracket hai, jaise print(f"{z:.2f}")
    mein hota hai.)-------
'''

def main():
    a=int(input("enter the first number "))
    b=int(input("enter the second number "))

    print(calc(a,b))

def calc(x,y):
    c=x+y
    return c

main()
