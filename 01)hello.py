name=input("What is your name :")
print("hello,", name)

print("hello, \"friend\"")

#####   STRING  ######
print(f"hello, {name}")

# remove whitespace from str var_name=var_name.strip()
name=name.strip()

# string captalization- just capatalize the very first letter of the string
name=name.capitalize()

# title is another function
name=name.title()

# Rather then writing all these lines seprately we can directly write:-
name=name.strip().title()
name=input("What is your name :").strip().title()


# Functions(Yes, print() is a built-in function in Python 3, and functions in general are reusable blocks of code designed to perform a specific task.)  
# Arguments(is an input to a function that somehow influences its behaviour)
# Bugs is a mistake in a program
# Variable can store any value inside it
# Pseudocode is a rough draft of your program written in plain English rather than strict Python code.
"""
the documentation for the python print function :
docs.python.org/3/library/functions.html
    it is a web address (URL) for the official Python 3 documentation.
    Specifically, this page serves as the master reference guide for all Built-in Functions in Python.

    if i go more precisly and i just wanna check a particular function lets say print then :-
    docs.python.org/3/library/functions.html#print
    -- after this we got --print(*objects, sep=' ', end='\n', file=None, flush=False)--

    for string documentation and its methd we do:-
    docs.python.org/3/library/stdtypes.html#string-methods
"""
''' In Python, a "format string" (usually called an f-string) is a string with the letter f right before the quotes,
    allowing you to put variables directly inside {} curly braces.
    print(f"hello, {x}")
    '''

