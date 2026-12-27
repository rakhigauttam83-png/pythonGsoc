'''
---A function in Python is a reusable block of code defined with def that runs only when you call it, helping you 
avoid repetition and organize logic.-----

'''
'''---------------------------------------------------------------------------------------------------
def hello():
    print("hello")
    
# Ask the name
name=input("What is your name :").strip().title()

hello()

# print the name of user 
print(name)
-----------------------------------------------------------------------------------------------------'''

# Lets pass some parameters to this 
'''def hello(to='world'):
    print("hello",to)
'''
'''
---- def hello(to="world"): ka matlab hai ki aap ek hello naam ka function bana rahe hain jiska default input 
"world" hai.------
'''

def main():
    name=input("enter your name  ")
    hello(name)

def hello(to='world'):
    print("hello",to)


main()
'''
--- jab hum koi argument function calling k time p nahi den g to sirf hello world print ho ga but jab humm argument 
den g to hello value of name print ho ga.

Scope in Python defines the region of code where a variable or name is accessible, which Python resolves using
the LEGB rule(LEGB stands for Local, Enclosing, Global, and Built-in, which is the exact order Python follows to
search for a variable name when you use it.)
'''

'''
In programming, the caller is the code (or function) that invokes another function, while the callee is the function
being called to perform a task.'''





