'''------------------------------------------------------------------------------------------------------------------
Python libraries are reusable collections of pre-written code that allow you to perform common tasks without writing
everything from scratch [Highlight end] . They range from built-in modules included with Python to hundreds of 
thousands of specialized third-party packages hosted on the [Python Package Index (PyPI)].

Python mein Module ek simple .py file hoti hai jisme functions, variables, aur classes ka collection store hota hai 
taaki code ko alag-alag parts mein organize aur reuse kiya ja sake. Jab hum kisi bade project par kaam karte hain, 
toh saara code ek hi file mein likhne ke bajaye hum use alag modules mein divide kar dete hain, jisse code readable 
aur easy to maintain banta hai. Kisi bhi module ke code ko apni current file mein use karne ke liye import keyword 
ka use hota hai (jaise import math ya import random), aur dot notation (math.sqrt(16)) ki help se uske functions 
access kiye jaate hain. Python mein do main types ke modules hote hain: Built-in modules (jo Python ke saath pehle 
se aate hain, jaise math, random, os) aur User-defined modules (jo programmer apni need ke hisaab se khud create 
karta hai). Iske alawa, from keyword se kisi module ka sirf ek specific function import kiya ja sakta hai, aur as 
keyword se module ko ek short alias (nickname) diya ja sakta hai.
-------------------------------------------------------------------------------------------------------------------
'''

########## random modeule #########

'''
https://docs.python.org/3/library/random.html -You can view the official Python random module documentation directly
on Python.org.

In simple terms, Python’s random module is a built-in toolbox that lets your program make unpredictable choices 
or generate random numbers.
In Python, import is a built-in keyword used to load external modules or libraries into your current program so 
you can reuse their functions, classes, and variables.

'''
'''
import random
seq=[20,30,40,10]
print(random.choice(seq))'''

'''
This code randomly selects and prints one single number from the list [20, 30, 40, 10].
Every time you run it, the output will be either 20, 30, 40, or 10, with each number having an equal (25%) chance 
of being picked.
'''

#### from keyword 
'''
In Python, from is a built-in keyword primarily used with import to pull specific functions, classes, or variables 
directly from a module, though it is also used in exception handling and generators.
we can also write the above code as :-
'''

'''from random import choice
seq=["heads","tails"]
print(choice(seq))
'''
'''This code simulates a simple coin toss in Python and prints either "heads" or "tails" at random. In the first line, 
from random import choice pulls only the choice function out of Python's built-in random module, allowing you to 
use choice() directly without typing random. in front of it. The second line creates a list named seq that holds 
the two possible string outcomes, "heads" and "tails". Finally, print(choice(seq)) randomly picks one of those two 
items with an equal 50% chance and displays the result on the screen.'''

'''----------------------------------------------------------------------------------------------------------------
Hum from random import choice ka use isliye karte hain taaki hamara code chhota, clean aur padhne mein aasan rahe, 
kyunki isse humein baar-baar random. likhne ki zaroorat nahi padti aur hum seedha choice() likh sakte hain. Jab 
aapko kisi module se sirf ek ya do specific functions chahiye hote hain aur unhe code mein kai baar use karna hota 
hai, toh from ... import likhne se typing bachti hai aur file ke top par hi saaf dikh jata hai ki aap kaunsa tool 
use kar rahe hain. Lekin, agar aapke program mein pehle se hi choice naam ka koi variable bana hai ya aapko random 
module ke bahut saare functions chahiye, toh normal import random likhkar random.choice() use karna zyada safe aur 
clear rehta hai taaki naming clash na ho.
-----------------------------------------------------------------------------------------------------------------'''

'''######### random.randint(a,b) # to generate the random number between a and b
print(random.randint(1,100))

for _ in range(10):
    print(random.randint(1, 100))''' # if to generate the more numbers 

######### random.shuffle(x)
'''----------------------------------------------------------------------------------------------------------------
Python mein random.shuffle(x) kisi list x ke items ko randomly aage-peeche (rearrange) kar deta hai, bilkul waise 
hi jaise hum khelne se pehle taash ke patte (cards) phent-te hain.
Yeh function in-place kaam karta hai—iska matlab hai ki yeh aapki original list ko hi badal deta hai aur koi nayi 
list return nahi karta (yeh None return karta hai).
----------------------------------------------------------------------------------------------------------------'''

'''cards = ["Ace", "King", "Queen", "Jack"]
random.shuffle(cards)
for card in cards:
    print(card) '''

############### STATISTICS LIBRARY #####################
'''---------------------------------------------------------------------------------------------------------------
Python mein statistics ek built-in standard library hai jo numeric data par mathematical statistics (jaise mean, 
median, mode, aur standard deviation) calculate karne ke kaam aati hai, aur iske liye aapko koi external package 
install karne ki zaroorat nahi padti. Bilkul random module ki tarah, aap ise apne code mein import statistics 
likhkar load kar sakte hain aur phir kisi bhi number list par statistics.mean(), statistics.median(), ya 
statistics.stdev() jaise functions seedha apply kar sakte hain. Chhote Python lists par basic statistical 
calculations karne ke liye yeh sabse aasan aur fast tareeka hai, jabki bahut bade datasets ke liye baad mein NumPy 
ya Pandas ka use kiya jata hai.

https://docs.python.org/3/library/statistics.html -documentation for statistics library
-----------------------------------------------------------------------------------------------------------------'''
'''
import statistics
x=[20,23,34,19,45]
print(statistics.mean(x))
print(statistics.stdev(x))'''

#### COMMAND LINE ARGUMENTS ####### 
'''----------------------------------------------------------------------------------------------------------------
Python mein command line arguments woh inputs ya values hoti hain jo hum program ko run karte waqt seedha terminal 
ya command prompt se pass karte hain, taaki humein code ke andar baar-baar input() function ka use na karna pade. 
Iske liye hum Python ke built-in sys module ko import karte hain, jo terminal se di gayi saari values ko sys.argv 
naam ki ek list mein string format mein store kar leta hai—jismein sys.argv par aapki Python file ka naam hota hai 
aur sys.argv ya uske aage ke indexes par aapke pass kiye gaye actual arguments hote hain. Yeh tareeka scripts ko 
automate karne aur terminal se tezi se data dene ke liye bahut useful hai, bas dhyan rakhna hota hai ki agar user 
koi argument pass na kare toh IndexError se bachne ke liye pehle len(sys.argv) check kar lein.

https://docs.python.org/3/library/sys.html
-------------------------------------------------------------------------------------------------------------------'''

## sys module  for system ###

'''import sys

print(sys.argv)
print(sys.argv[0])
print(sys.argv[1])
print(sys.argv[2])'''

'''
Command Line Arguments are values passed to a Python program while running it through the terminal. They allow us 
to provide data without using input(). For this, we use the sys module and sys.argv. sys.argv stores all arguments 
in a list. Indexing starts from 0, where sys.argv[0] stores the file name, sys.argv[1] stores the first argument 
and sys.argv[2] stores the second argument. All arguments are strings by default, so we use int() or float() for 
numerical calculations. They are useful in calculators, file processing, automation and Machine Learning scripts.
'''

'''--------------------------------------------------------------------------------------------------------------------
COMMAND LINE ARGUMENTS IN PYTHON

Command Line Arguments are values passed to a Python program while running it through the terminal. They allow us 
to provide data without using input().

For using command line arguments, we import the sys module and use sys.argv.

1. sys module:
sys is a built-in Python module that provides access to system-related information.

2. sys.argv:
sys.argv stores all command line arguments in the form of a list.

Example:

import sys
print(sys.argv)

Terminal:
python hello.py Rakhi 123

Output:
['hello.py', 'Rakhi', '123']

3. Indexing in sys.argv:
sys.argv[0] = Python file name (hello.py)
sys.argv[1] = First argument (Rakhi)
sys.argv[2] = Second argument (123)

Indexing always starts from 0.

4. Practical Example:

import sys

a = int(sys.argv[1])
b = int(sys.argv[2])

print(a+b)

Terminal:
python calc.py 10 20

Output:
30

Here, int() is used because command line arguments are strings by default. We convert them into integers to perform 
calculations.

5. Uses of Command Line Arguments:
- Passing numbers to a calculator.
- Providing file names for file processing.
- Passing dataset names in Data Science.
- Providing parameters for Machine Learning models.
- Automating tasks.

6. Difference between input() and Command Line Arguments:

input():
Takes input after the program starts running.

Command Line Arguments:
Takes values while starting the program through the terminal.

IMPORTANT POINTS:
- We use the sys module and sys.argv.
- sys.argv stores arguments in a list.
- sys.argv[0] stores the file name.
- sys.argv[1] stores the first argument.
- sys.argv[2] stores the second argument.
- All arguments are strings by default.
- Use int() or float() for numerical calculations.

Remember: Command Line Arguments allow us to provide data while running a program without using input().
---------------------------------------------------------------------------------------------------------------'''

import sys
'''
try:
    print("hello",sys.argv[1])
except IndexError:
    print("too less argument ")'''

# rather than using try and except we can use it with conditional loops

'''if (len(sys.argv))<2:
    print("too few arguments ")
elif (len(sys.argv))>2:
    print("too many arguments")
else:
    print("hello",sys.argv[1])'''


# if i want to print entire name rakhi gautam in output on index 1 then i have to write "rakhi gautam"

####### sys.exit() ######

''' -------- In Python, sys.exit() is a built-in function from the sys module that immediately stops and exits your 
program, often used when an error occurs or when invalid command line arguments are given.-----'''
'''
if (len(sys.argv))<2:
    sys.exit("too few arguments ")
elif (len(sys.argv))>2:
    print("too many arguments")

print("hello",sys.argv[1])'''
# if doing python "9)Libraries.py" rakhi gauttam with this code still showing output as too many argumnet and 
# hello rakhi

'''When you run python name.py rakhi gautam in the terminal, Python creates a sys.argv list containing three items 
(['name.py', 'rakhi', 'gautam']), making len(sys.argv) equal to 3. If your elif len(sys.argv) > 2: block uses 
print("too many arguments") instead of sys.exit(), Python only displays the warning message and keeps executing the 
rest of the script—and because sys.argv ('rakhi') still exists in the list, it avoids an IndexError and goes on to 
print "hello rakhi" while ignoring 'gautam'. Using sys.exit("too many arguments") is essential because it prints 
the error and immediately terminates the program before reaching the final greeting line (and if your terminal only 
showed one line while print() was in your editor, it usually means the file wasn't saved with Ctrl + S before 
running).
'''

'''if (len(sys.argv))<2:
    sys.exit("too few arguments ")

for arg in sys.argv[1:]:
    print("hello",arg)
'''
# output:- 
# hello rakhi
# hello gautam
# hello indoriya

# In Python, slices let you extract a specific portion (sub-list or substring) of a sequence like a list or string 
# using the syntax sequence[start:stop:step].

### package :-
'''Python mein ek package bilkul ek folder jaisa hota hai jisme hum ek hi category ke alag-alag modules (Python 
files) ko ek saath rakhte hain. Jaise hum apne computer mein gaano, photos aur documents ke liye alag folders banate 
hain taaki sab kuch organized rahe, waise hi bade projects mein code ko saaf aur manageable rakhne ke liye packages
ka use hota hai. Har package folder ke andar aksar ek khaas __init__.py file hoti hai jo Python ko batati hai ki yeh 
ek normal folder nahi balki ek package hai. Hum khud ke packages bhi bana sakte hain aur internet se third-party 
packages (jaise requests, numpy, ya cowsay) bhi pip tool ki madad se install karke apne code mein import kar sakte 
hain.'''

### PyPI(python package index ):-
'''----------------------------------------------------------------------------------------------------------------
 PyPI (jise "pie-pea-eye" pronounce kiya jata hai) Python packages ke liye ek Play Store ya App Store jaisa hai. 
 Iski official website PyPI.org hai, jahan lakhon free open-source packages (jaise pandas, requests, numpy, ya 
 cowsay) pehle se bane hue milte hain. Jab hum apne terminal mein pip install package_name command chalate hain, 
 toh pip tool seedha PyPI ke server se us package ko dhoondh kar hamare computer mein download aur install kar deta 
 hai. Isse humein har cheez ka code shuru se nahi likhna padta, balki hum doosron ke banaye hue ready-made packages 
 ko aasani se apne projects mein use kar sakte hain.
-------------------------------------------------------------------------------------------------------------------'''

### PIP:-
'''----------------------------------------------------------------------------------------------------------------
Simple words mein, pip ek command-line tool hai jo aapko terminal se hi external Python packages (jaise cowsay, 
requests, ya numpy) ko apne system mein laane ki suvidha deta hai. Jab aap terminal mein pip install cowsay likhte 
hain, toh pip seedha PyPI (Python Package Index) ke server par jata hai, us package ki files aur uski dependencies 
ko download karta hai, aur aapke Python environment mein setup kar deta hai. Python 3.4 aur uske baad ke versions 
mein pip pehle se pre-installed aata hai, isliye humein ise alag se download nahi karna padta.

------------------------------------------------------------------------------------------------------------------'''

############ APIs #################

'''----------------------------------------------------------------------------------------------------------------
API (Application Programming Interface) rules aur protocols ka ek set hai jo do alag-alag software applications ko 
aapas mein communicate karne aur data share karne ki anumati deta hai.

Ek API kisi software ya web service ka woh interface hota hai jo ek program ko doosre program ki functionality ya 
data ko access karne ki suvidha deta hai, bina uske internal code ko jaane ya badle. Yeh ek messenger ya bridge ki 
tarah kaam karta hai jo client (jaise aapka Python program) se request leta hai, server tak pahunchata hai, aur 
wahan se milne wale response (aksar JSON format mein) ko wapas client tak laata hai. Is tarah developers bina har 
feature ko shuru se banaye, doosri services (jaise weather data, payment gateways, ya music libraries) ko apne 
programs mein aasani se integrate kar sakte hain.
------------------------------------------------------------------------------------------------------------------'''

########### REQUESTS #####################
'''----------------------------------------------------------------------------------------------------------------
Python mein requests ek aisi library hai jo aapke program ko ek web browser ki tarah internet se baat karne layak 
banati hai. Kyunki yeh Python ke saath pre-installed nahi aati, isliye ise pehle terminal mein pip install requests 
likh kar PyPI se download karna padta hai. Iska sabse zyada istemal kisi website ya API URL se data fetch karne ke 
liye requests.get("URL") function ke zariye hota hai. Jab server se response aata hai, toh requests humein status 
code (response.status_code, jaise 200 matlab success) check karne aur mile hue data ko aasani se Python dictionary 
(response.json()) mein badalne ki suvidha deta hai, jisse APIs ke saath kaam karna bahut simple ho jata hai.

pypi.org/project/requests -documentation

##### request.get()
Jab aap apne Python program mein kisi website ka content ya kisi API se live data (jaise weather, songs, ya news) 
mangwana chahte hain, toh aap requests.get("URL") ka use karte hain. Yeh bilkul waise hi kaam karta hai jaise aap 
apne web browser ke address bar mein koi link type karke Enter dabate hain. Jab yeh function run hota hai, toh yeh 
internet ke zariye us server se judta hai aur badle mein ek Response object return karta hai (jise hum aksar 
response naam ke variable mein save karte hain). Is response object ke andar server ka status code 
(response.status_code), raw text (response.text), aur JSON data (response.json()) maujood hota hai jise hum apne 
code mein aage use kar sakte hain.
------------------------------------------------------------------------------------------------------------------'''

## Simple words mein JSON (JavaScript Object Notation) ek lightweight text-based format hai jiska use internet par 
# APIs aur servers ke beech data store aur exchange karne ke liye hota hai.

import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
print(json.dumps(response.json(),indent=2))


'''
Yeh code command-line se kisi artist ya gaane ka naam lekar Apple iTunes ki API se uska JSON data fetch karta hai 
aur use terminal par print karta hai.

Line-by-Line Explanation:

1. import requests aur import sys
	• requests library internet se API data mangwane ke liye import ki gayi hai.
	• sys module terminal se user ka input (sys.argv) lene aur zaroorat padne par program ko exit karne ke liye 
      import kiya gaya hai.
2. if len(sys.argv) != 2: aur sys.exit()
	• sys.argv mein file ka naam (index 0) aur user ka diya gaya word (index 1) hota hai.
	• Yeh line check karti hai ki terminal mein total 2 cheezein (file name + 1 search word, jaise python itunes.py 
      weezer) likhi gayi hain ya nahi. Agar user ne kuch nahi likha ya ek se zyada words likhe, toh sys.exit() 
      program ko wahin rok deta hai.
3. response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
	• Yeh iTunes API ke URL par GET request bhejta hai.
	• entity=song batata hai ki humein gaana search karna hai, limit=1 ka matlab sirf ek result chahiye, 
      aur + sys.argv[1] URL ke end mein user ka search word (jaise weezer) jod deta hai.
	• Server se jo bhi reply aata hai, woh response naam ke variable mein save ho jata hai.
4. print(response.json())
	• Server jo data bhejta hai woh JSON format mein hota hai.
	• .json() method us data ko ek Python dictionary mein badal deta hai aur print() use terminal par dikha deta hai.

-------------------------------------------------------------------------------------------------------------------'''

######### JSON LIBRARY:-
'''Python mein json library pehle se pre-installed aati hai, isliye ise pip se install karne ki zaroorat nahi hoti, 
bas code mein import json likhna hota hai. Jab hum kisi API se data mangwate hain ya kisi file mein data save karte 
hain, toh aksar data JSON format mein hota hai jo dekhne mein kaafi uljha hua (ek hi line mein) lag sakta hai. Is 
library ke main functions mein json.dumps() (Python dictionary ko JSON string mein badalne ke liye, aur indent=2 
lagakar use sundar aur readable format mein print karne ke liye) aur json.loads() (JSON string ko wapas Python 
dictionary mein badalne ke liye) shamil hain. CS50P ke iTunes example mein iska use raw JSON output ko saaf-suthre 
tareeke se screen par dikhane ke liye kiya jata hai.

json.dumps():- Python mein json.dumps() (jiska full form "dump string" hai) ka use kisi Python object—jaise 
dictionary—ko ek valid JSON string mein badalne ke liye kiya jata hai. Jab hum kisi API se milne wale data ko 
normal print() karte hain, toh poora data ek hi lambi line mein uljha hua dikhai deta hai, lekin json.dumps(data, 
indent=2) ka use karne se har key aur value nayi line mein 2 spaces ke gap ke saath saaf aur readable format mein 
print hoti hai. Iske alawa, yeh Python ke data types ko automatically JSON standards mein badal deta hai (jaise 
True ko true aur None ko null mein), taaki data ko aasani se padha ya kisi server par bheja ja sake.
'''
































































