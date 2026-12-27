'''
Python mein Loops ka use kisi code block ko baar-baar repeat (chalaane) ke liye kiya jaata hai jab tak koi condition
True rahe ya saare items khatam na ho jaayein.

--- Python mein while loop ek control flow statement hai jo kisi code block ko tab tak baar-baar chalata rehta hai
    jab tak di gayi condition True rehti hai.------
'''

i=3
while i!=0:
    print("hello")
    i=i-1 # can also write i-=1

'''

-----for Loop (Sequence / Range-Based)--------
Yeh loop kisi sequence (jaise list, string, ya range()) ke har item par ek-ek karke chalta hai.

Python mein List ek ordered aur mutable (badalne layak) collection hai, jismein aap ek saath alag-alag items 
(numbers, strings, ya even doosri lists) square brackets [ ] ke andar store kar sakte hain.

'''

'''for i in [0,1,2]:     # list is [0,1,2]
    print("hello")
'''
for i in range(3):
    print("hello")  # we can also do for _ in range()

print("hello\n"*3,end='')

'''
Python mein while True: ek aisa loop banata hai jo tab tak chalta rehta hai jab tak aap use andar se break keyword 
se rok na dein (kyunki condition True hamesha sahi rehti hai).

'''
while True:
    n = int(input("Positive number enter karein: "))
    if n > 0:
        break  # Sahi input milte hi loop se bahar nikal jaayein
    print("Galat input! Dobara try karein.")

print("Aapne sahi number dala:", n)


'''-----------------------------------------------------------------------------------------------------------------
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n  # Yeh loop ko break bhi karega aur n ko return bhi!
-------------------------------------------------------------------------------------------------------------------

Is code mein diya gaya get_number() function user se tab tak input leta rehta hai jab tak woh ek positive number 
(n > 0) enter na kar de. Ismein while True: ek infinite loop chalata hai jo har baar user se n ki value poochta hai;
agar user 0 ya koi negative number daalta hai toh if n > 0: condition False ho jaati hai aur loop dobara sawaal 
poochta hai, lekin jaise hi user koi positive integer daalta hai toh break statement loop ko turant tod kar bahar 
nikal aata hai aur last line mein return n us valid number ko function ke bahar wapas bhej deta hai.

------------------------------------------------------------------------------------------------------------------

list m hum kkra sakte hai for student in students where students=['a','b','c']
'''


#### dictionary #####
'''
Python mein Dictionary (dict) ek aisa data structure hai jo data ko key: value pairs ke form mein store karta 
hai—bilkul ek real dictionary (word aur uska meaning) ya phonebook (naam aur phone number) ki tarah.

--------------------------------------------------------------------------------------------------------------
When you run a for loop directly on a Python dictionary, it iterates over the keys by default
-------------------------------------------------------------------------------------------------------------
'''

students={
    "hermione":"Griffindor",
    "harry":"Griffindor",
    "Ron":"door house "
}

# print(students["Ron"])
for student in students:
    print(student,students[student],sep=', ')

'''
------------------------------------------------------------------------------------------------------------------
Jab hum Python mein kisi dictionary par direct for loop chalate hain (jaise for student in students:), toh loop 
variable (student) by default sirf dictionary ki keys ko ek-ek karke uthata hai, values ko nahi. Agar humein key ke 
saath uski value bhi print karni ho, toh humein dictionary ke naam ke saath square brackets mein us key ko pass 
karna hota hai—yaani students[student] likhna hota hai. Yahan hamesha dhyan rakhna chahiye ki dictionary ka naam 
pehle aur key brackets ke andar aati hai (dictionary[key]); agar galti se student[students] likh diya, toh Python 
string ke andar dictionary dhundhne ki koshish karega aur TypeError dega. Iske alawa, agar humein sirf values 
chahiye toh .values() aur agar key aur value dono ek saath chahiye toh .items() method ka use kiya ja sakta hai.
-------------------------------------------------------------------------------------------------------------------
'''

for value in students.values():
    print(value)

'''
-----------------------------------------------------------------------------------------------------------------
Agar humein dictionary par for loop chalate waqt keys ko ignore karke sirf values chahiye hon, toh hum dictionary 
ke saath .values() method ka use karte hain (jaise for value in students.values():). Yeh method dictionary ki saari 
values ko ek-ek karke return karta hai, bhale hi koi value repeat ho rahi ho. Yahan yeh dhyan rakhna zaroori hai ki
method ka naam plural hota hai—yaani .values(), .keys(), aur .items(). Agar galti se singular .value() likh diya, 
toh Python AttributeError: 'dict' object has no attribute 'value' dega.
-----------------------------------------------------------------------------------------------------------------
'''


'''
-----------------------------------------------------------------------------------------------------------------
Jab humein ek hi item ke baare mein multiple details store karni hoti hain (jaise har student ka name, house, aur 
patronus), toh hum list of dictionaries banate hain—yaani ek badi list [] ke andar har record ke liye ek alag 
dictionary {} rakhte hain. Isme list ke index numbers (0, 1, 2...) alag-alag students ko darshate hain, aur har 
dictionary ke andar keys ("name", "house", "patronus") same rehti hain. Jab hum is par for student in students: 
loop chalate hain, toh student har baar ek poori dictionary uthata hai, jisme se values nikalne ke liye hum 
student["name"] ya student["house"] likhte hain. Iske alawa, agar kisi key ke paas koi value nahi hai 
(jaise Draco ka patronus khali hai), toh Python mein khaali jagah dikhane ke liye special keyword None 
(bina quotes ke) ka use kiya jata hai.
-------------------------------------------------------------------------------------------------------------------
'''


### list of dictionary ####

students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None}
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ") # result will contain values only

##################################################################################################################

def main():
    print_square(3)


def print_square(size):
    # For each row in square
    for i in range(size):
        # For each brick in row
        for j in range(size):
            # Print brick without moving to a new line
            print("#", end="")
        # Move to a new line after finishing the row
        print()


main()

'''---------------------------------------------------------------------------------------------------------------
Jab hum ek for loop ke andar dusra for loop likhte hain, toh use Nested Loop kehte hain, jo 2D grid ya pattern 
(jaise Mario bricks) print karne ke kaam aata hai. Is code mein outer loop (for i) har ek row ko control karta hai, 
jabki inner loop (for j) ek row ke andar har ek brick (column) ko print karta hai. Inner loop mein print("#", end="")
likhne se Python nayi line par nahi jaata aur # ko ek hi line mein chipka kar (###) print karta hai. Jaise hi inner
loop ek row poori karta hai, uske bahar likha khali print() cursor ko next line par bhej deta hai taaki agli row 
neeche print ho.

shorter code is :-
def main():
    print_square(3)


def print_square(size):
    for i in range(size):
        print("#" * size)


main()

# In the second code, print("#" * size) already moves to a new line automatically because we didn't pass end=""
-----------------------------------------------------------------------------------------------------------
'''
