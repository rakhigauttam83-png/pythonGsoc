'''----------------------------------------------------------------------------------------------------------------
File I/O (Input/Output) in Python allows a program to read data from external files and write data back to them so 
information is saved permanently even after the program finishes running. The process centers around the built-in 
open() function, which takes a filename and a mode—such as "r" for reading, "w" for writing (which creates a new 
file or overwrites an existing one), or "a" for appending new data to the end without deleting old content. Once 
opened, methods like read(), readline(), or readlines() retrieve content, while write() adds text to the file. 
Because open files consume system resources and can risk data corruption if left unclosed, Python recommends using 
a with statement (context manager) like with open("file.txt", "r") as file:, which automatically closes the file 
once the code block finishes, even if an error occurs

############# SORT ################
The sorted() function in Python is a built-in utility that takes any iterable—such as a list, tuple, string, or 
dictionary—and returns a brand-new list containing all the items arranged in ascending order by default, leaving 
the original collection completely unchanged. Unlike the list-specific .sort() method, which modifies a list in 
place and returns None, sorted() works on any iterable and always creates a separate sorted copy. It also accepts 
two optional keyword arguments for customization: reverse=True to sort items in descending order, and key to pass a 
function (like len or a lambda expression) that defines custom sorting rules, such as sorting strings by their 
length or sorting a list of dictionaries by a specific field.
-------------------------------------------------------------------------------------------------------------------'''

############## OPEN #####################
#Python mein open() function File I/O ka main gate hota hai, jo kisi file ka path aur mode lekar ek file object 
# return karta hai taaki aap us file se data read ya write kar sakein. Iske sabse common modes hain "r" existing 
# file read karne ke liye (jo default hota hai), "w" write karne ke liye (jo nayi file banata hai ya purani file ka 
# saara data mita kar naya likhta hai), "a" append karne ke liye (jo purane data ko delete kiye bina end mein naya 
# text jodta hai), aur "x" sirf tabhi nayi file banane ke liye jab wo pehle se maujood na ho (agar file pehle se 
# hai toh error aata hai). Alag-alag operating systems par special characters ko safely handle karne ke liye aap 
# encoding="utf-8" bhi de sakte hain, aur open() ko with statement ke saath use karna best hota hai—jaise with 
# open("notes.txt", "r", encoding="utf-8") as file:—kyunki block khatam hote hi Python file ko automatically close 
# kar deta hai aur system resources free ho jaate hain.
# https://docs.python.org/3/builtins/functions.html#open  ---- documentation

# name=input("what's your name? ")

'''file=open("names.txt","w")
file.write(name)
file.close()'''

'''file=open("names.txt","a")
file.write(f"{name}\n")
file.close()'''


'''In this code snippet, name = input("what's your name? ") first prompts the user to type their name and saves 
that text in the name variable, after which file = open("nameas.txt", "w") creates a new file named nameas.txt 
(or erases any existing content if the file already exists) and opens it in write mode. Next, file.write(name) 
writes the stored name directly into the file without adding a newline character at the end, and file.close() 
flushes the changes to disk and closes the file to free up system resources—though in everyday Python, developers 
usually replace the separate open() and .close() calls with a with block (with open("nameas.txt", "w") as file:) 
and write f"{name}\n" so the file closes automatically and each name sits on its own line..'''

################# WITH ##############################
# Python mein with statement ek context manager hota hai jo resource management (jaise File I/O) ko aasan aur safe 
# banata hai, kyunki yeh indented block khatam hote hi file ko automatically close kar deta hai. Jab aap with 
# open("nameas.txt", "w") as file: likhte hain, toh Python pehle file ko kholta hai, use file variable mein store 
# karta hai, aapke andar likhe commands chalata hai, aur phir block se bahar nikalte hi background mein file.close()
# chala deta hai—chahe code ke beech mein koi error ya exception hi kyun na aa jaye—jisse aapko alag se .close() 
# likhne ki zaroorat nahi padti aur data corrupt hone ya memory leak ka khatra khatam ho jata hai.

# with open("file.txt","mode") as file:
#   file.write(f"{name}\n")   

####################################################################################################################
# --- FILE READING IN PYTHON ("r" MODE) ---
# 1. open("filename", "r") -> File ko read mode mein kholta hai ("r" default mode hota hai).
# 2. Agar file exist nahi karti, toh Python 'FileNotFoundError' deta hai.
# 3. 'with' statement block khatam hote hi file ko automatically close kar deta hai.

# METHOD 1: .read() -> Poori file ka data ek hi string mein read karta hai (chhoti files ke liye best)
'''with open("names.txt", "r") as file:
    content = file.read()
    print(content)'''

# METHOD 2: for loop on file -> Ek-ek line read karta hai (badi files ke liye memory-friendly)
# .rstrip() -> Har line ke end mein chhupe '\n' (newline) ko hatata hai taaki extra blank line print na ho
'''with open("names.txt", "r") as file:
    for line in file:
        print(f"Hello, {line.rstrip()}")'''

# METHOD 3: .readlines() -> Saari lines ko ek Python list mein store karta hai (sorting ke liye useful)
'''with open("names.txt", "r") as file:
    lines = file.readlines()

for line in sorted(lines):
    print(f"Hello, {line.rstrip()}")'''

'''with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")'''

# Is code mein sabse pehle with open("students.csv") as file: ka use karke students.csv file ko safe tarike se read 
# mode mein open kiya gaya hai, jisse kaam khatam hone ke baad file apne aap close ho jati hai. Iske baad for line 
# in file: loop file ki har ek line ko ek-ek karke read karta hai. Har line ke end mein ek hidden newline character 
# (\n) hota hai, jise line.rstrip() hata deta hai, aur phir .split(",") us line ko comma (,) ke basis par tod kar 
# ek list (row) bana deta hai, jaise ["Hermione", "Gryffindor"]. Aakhir mein, print(f"{row[0]} is in {row[1]}") ek 
# f-string ka use karke us list ke pehle element (row[0], yani student ka naam) aur doosre element (row[1], yani 
# house ka naam) ko combine karke screen par clean sentence ke roop mein print karta hai.

'''
# Create an empty list to store formatted student strings
students = []

# Open the CSV file safely and read it line by line
with open("students.csv") as file:
    for line in file:
        # Remove trailing newline and unpack the two comma-separated values
        name, house = line.rstrip().split(",")
        # Add the formatted sentence to the students list
        students.append(f"{name} is in {house}")

# Sort the list alphabetically and print each student
for student in sorted(students):
    print(student)'''

'''----------------------------------------------------------------------------------------------------------------
Is code mein sabse pehle students = [] likh kar ek empty list banayi gayi hai jismein har student ka data ek 
dictionary ke roop mein store hoga. Iske baad with open("students.csv") as file: file ko open karta hai aur for 
line in file: har line ko read karke line.rstrip().split(",") ki madad se name aur house ko alag-alag variables 
mein unpack karta hai. Phir loop ke andar student = {} ek nayi empty dictionary banata hai, jismein 
student["name"] = name aur student["house"] = house ke zariye dono values save ki jati hain, aur 
students.append(student) us poori dictionary ko students list mein add kar deta hai. Aakhir mein, for student in 
students: list ki har dictionary par loop chalata hai aur print(f"{student['name']} is in {student['house']}") 
dictionary ki keys ('name' aur 'house') ka use karke har student ki details screen par print karta hai.
-------------------------------------------------------------------------------------------------------------------'''

'''
# Create an empty list to store student dictionaries
students = []

# Open the CSV file safely and read it line by line
with open("students.csv") as file:
    for line in file:
        # Remove trailing newline and unpack name and house
        name, house = line.rstrip().split(",")
        # Create a dictionary for each student
        student = {"name": name, "house": house}
        # Add the student dictionary to the list
        students.append(student)

# Accept 'student' as a parameter so sorted() can pass each dictionary in
def get_name(student):
    return student["name"]

# Sort the list of dictionaries in reverse alphabetical order by name and print
for student in sorted(students, key=get_name, reverse=True):
    print(f"{student['name']} is in {student['house']}")'''

'''-----------------------------------------------------------------------------------------------------------------
Is code mein sabse pehle students = [] likh kar ek empty list banayi gayi hai, aur phir with open("students.csv") 
as file: ke zariye file ko open karke har line se name aur house ko split kiya gaya hai. Loop ke andar har student 
ke liye ek dictionary (student = {"name": name, "house": house}) banakar students list mein append kiya gaya hai, 
jisse students ek list of dictionaries ban jati hai. Ab kyunki Python ko direct nahi pata hota ki dictionaries ko 
kis basis par sort karna hai, isliye ek helper function def get_name(student): banaya gaya hai jo ek dictionary 
input leta hai aur uski "name" key ki value return karta hai. Jab sorted(students, key=get_name, reverse=True) 
chalta hai, toh sorted() automatically list ki har dictionary ko ek-ek karke get_name function mein bhejta hai 
(isliye key=get_name ke aage brackets () nahi lagate), aur wahan se mile naam ke basis par list ko ulte alphabetical 
order (Z se A, reverse=True ki wajah se) mein sort karta hai. Aakhir mein for loop har sorted dictionary ko print 
kar deta hai.----------------------------------------------------------------------------------------------------'''
'''
students = []

# Open the CSV file safely and read it line by line
with open("students.csv") as file:
    for line in file:
        # Remove trailing newline and unpack name and house
        name, home = line.rstrip().split(",")
        # Create a dictionary and add it to the list
        students.append({"name": name, "home":home})

# Sort using an inline lambda function instead of def get_name(student)
for student in sorted(students, key=lambda student: student["name"], reverse=True):
    print(f"{student['name']} is in {student['home']}")'''

# You hit a ValueError: too many values to unpack (expected 2) because line 1 of students.csv (Harry,Number Four, 
# Privet Drive) contains two commas, so .split(",") breaks it into 3 pieces (['Harry', 'Number Four', 
# ' Privet Drive']) instead of 2.

'''----------------------------------------------------------------------------------------------------------------
Jab kisi function ka kaam sirf ek hi baar aur ek hi line ka ho (jaise get_name), toh alag se def likhne ke bajay 
hum lambda (anonymous/bina naam wala function) use karte hain. Yahan lambda student: student["name"] bilkul def 
get_name(student): return student["name"] ki tarah hi kaam karta hai—colon (:) ke left side wala student input 
parameter hai (jo sorted() ek-ek karke list se bhejta hai), aur colon ke right side wala student["name"] woh value 
hai jo automatically return hoti hai. Isse code chhota aur clean ho jata hai kyunki humein ek single-use function 
ko naam dene ki zaroorat nahi padti.
------------------------------------------------------------------------------------------------------------------'''

################################ CSV LIBRARY ############################################

# Python ki built-in csv library CSV (Comma-Separated Values) files ko safely
# read aur write karne ke liye use hoti hai. Jab hum normal .split(",") use
# karte hain aur kisi value ke andar pehle se comma hota hai (jaise
# "Number Four, Privet Drive"), toh .split(",") usse galat tarike se extra
# parts mein tod deta hai jisse ValueError aa jata hai. Is problem ko solve
# karne ke liye hum import csv karte hain aur csv.reader(file) function ka use
# karte hain. csv.reader() double quotes (" ") ke andar wale commas ko ignore
# karta hai aur sirf asli column separators par hi data ko split karta hai,
# saath hi yeh har line ke end se extra newline (\n) bhi khud hi hata deta hai
# isliye .rstrip() lagane ki zaroorat nahi padti.
'''
import csv

students = []

with open("students.csv", newline="") as file:
    reader = csv.reader(file)
    for name, home in reader:
        students.append({"name": name, "home": home})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
'''

# MISTAKES & FIXES NOTES (CSV Parsing Errors):
#
# Mistake 1: "ValueError: too many values to unpack (expected 2)"
# Reason: students.csv ki pehli line mein "Number Four, Privet Drive" ke andar
# ek extra comma tha, aur woh double quotes (" ") mein band nahi tha. Isliye
# Python ne ek line ko 2 ki jagah 3 parts mein tod diya.
# Fix: Comma wali value ko double quotes mein likha -> Harry,"Number Four, Privet Drive"
# aur .split(",") ki jagah import csv aur csv.reader() ka use kiya.
#
# Mistake 2: "ValueError: not enough values to unpack (expected 2, got 0)"
# Reason: students.csv ke bilkul end mein ek extra khali (blank) line reh gayi
# thi (ya Windows line endings ki wajah se empty row read ho rahi thi). Jab
# csv.reader ne khali line padhi, toh usne empty list [] return ki jisme 0 items the,
# aur "for name, home in reader:" ko 2 values nahi milin.
# Fix:
# 1. CSV file ke end se extra blank lines delete kin aur open() mein newline="" lagaya.
# 2. Code mein "if not row: continue" lagaya taaki agar galti se koi khali line
#    aa bhi jaye toh Python usse skip kar de aur program crash na ho.
'''
import csv

students = []

with open("students.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if not row:  # Khali (empty) lines ko safely skip karne ke liye
            continue
        name, home = row
        students.append({"name": name, "home": home})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")'''


#### documentation https://docs.python.org/3/library/csv.html

####################################################################################################################

# students.csv FILE CONTENT (Headers ke saath):
#
# name,home
# Harry,"Number Four, Privet Drive"
# Ron,The Burrow
# Draco,Malfoy Manor
#
# -------------------------------------------------------------------------
#
# csv.DictReader NOTES (Hinglish):
#
# 1. Kya hai csv.DictReader?
#    csv.reader har row ko ek list (jaise ['Harry', 'Number Four, Privet Drive'])
#    ki tarah deta hai, jisme humein index (row[0], row[1]) yaad rakhna padta hai.
#    Lekin csv.DictReader CSV file ki pehli line (headers, jaise "name,home") ko
#    dictionary ki keys bana deta hai, aur har agli row ko ek dictionary ki
#    tarah return karta hai: {'name': 'Harry', 'home': 'Number Four, Privet Drive'}.
#
# 2. Iske Fayde (Advantages):
#    - Column order se farak nahi padta: Agar aap CSV file mein columns ki jagah
#      badal bhi dein ("home,name" kar dein), tab bhi row["name"] aur row["home"]
#      bilkul sahi data nikalenge. Code break nahi hoga.
#    - Code padhne mein aasan hota hai: row[1] likhne se zyada clear row["home"]
#      likhna hota hai.
#    - Double quotes (" ") wale commas aur blank lines ko bhi yeh safely handle
#      karta hai.
#
# Zaroori Baat: csv.DictReader use karne ke liye students.csv ki pehli line mein
# column headers (name,home) likhna zaroori hai!
'''
import csv

students = []

with open("students.csv", newline="") as file:
    reader = csv.DictReader(file)  # Pehli row ko headers maan kar DictReader banaya
    for row in reader:
        # Har row pehle se hi ek dictionary hai, isliye key ke naam se data nikala
        students.append({"name": row["name"], "home": row["home"]})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
'''

# COLUMN ORDER CHANGE NOTE (csv.DictReader):
#
# Agar hum CSV file mein columns ka order (jagah) badal bhi dein, toh bhi
# csv.DictReader wala code break nahi hota aur bilkul sahi output deta hai.
#
# Example: Maan lijiye students.csv mein "name,home" ki jagah "home,name" kar diya:
#
# home,name
# "Number Four, Privet Drive",Harry
# The Burrow,Ron
# Malfoy Manor,Draco
#
# - csv.reader (Position-based): Yeh index (row[0], row[1]) par depend karta hai,
#   isliye columns swap karne par name mein address aur home mein naam aa jayega
#   (logic galat ho jayega).
# - csv.DictReader (Key-based): Yeh pehli row (headers) se keys banata hai,
#   isliye row["name"] hamesha naam hi nikalega aur row["home"] hamesha ghar hi
#   nikalega, chahe column pehle ho ya baad mein, ya beech mein koi naya column
#   (jaise "house") add ho jaye.

######################### WRITING IN CSV ##############################


# WRITING TO CSV NOTES (csv.writer & csv.DictWriter - Hinglish):
#
# Python se CSV file mein naya data likhne ke 2 main tarike hain:
#
# 1. csv.writer(file):
#    - Yeh data ko ek LIST (jaise [name, home]) ke form mein CSV file mein
#      likhta hai.
#    - writer.writerow([name, home]) ek poori row file mein add kar deta hai.
#    - Agar kisi value mein comma ho (jaise "Number Four, Privet Drive"), toh
#      csv.writer usse khud hi double quotes (" ") mein band kar deta hai taaki
#      CSV format kharab na ho.
#
# 2. csv.DictWriter(file, fieldnames=[...]):
#    - Yeh data ko ek DICTIONARY (jaise {"name": name, "home": home}) ke form
#      mein likhta hai.
#    - Isme `fieldnames=["name", "home"]` dena zaroori hota hai taaki Python ko
#      pata rahe ki dictionary ki kaunsi key kis column mein aur kis order mein
#      likhni hai.
#    - Agar aap bilkul nayi CSV file ("w" mode mein) bana rahe hain, toh pehle
#      writer.writeheader() call karke column headers ("name,home") likh sakte hain.
#
# Zaroori Baatein:
# - Purana data bachaye rakhne aur neeche naya data jodne ke liye file ko "a"
#   (append) mode mein kholte hain.
# - Windows par extra blank lines se bachne ke liye open() mein `newline=""`
#   lagana zaroori hai.

'''import csv

name = input("What's your name? ")
home = input("Where's your home? ")

# --- Method 1: csv.writer (List ke saath) ---
with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, home])

# --- Method 2: csv.DictWriter (Dictionary ke saath) ---
with open("students.csv", "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})
'''
# BINARY FILE I/O NOTES ##############################################################:
#
# Jab hum images, GIFs, PDFs ya executables jaise non-text files ke saath
# kaam karte hain, toh text mode ("r"/"w") corrupt ya UnicodeDecodeError de
# sakta hai. Isliye binary mode ("rb" = read binary, "wb" = write binary)
# use karte hain, jisme data string ki jagah raw bytes mein aata-jata hai.
# Note: Binary mode mein encoding ya newline="" pass karne ki zaroorat nahi hoti.

'''with open("input.gif", "rb") as src:
    data = src.read()  # bytes object (e.g. b"\x47\x49\x46\x38...")

with open("copy.gif", "wb") as dst:
    dst.write(data)'''

# PILLOW (PIL) LIBRARY NOTES (Hinglish):
#
# 1. Pillow kya hai?
#    Pillow (Python Imaging Library / PIL) ek third-party library hai jo
#    images (PNG, JPG, GIF) ko open, resize, edit aur save karne ke kaam aati hai.
#    Install karne ke liye terminal mein `pip install pillow` chalate hain,
#    lekin code mein `from PIL import Image` likh kar import karte hain.
#
# PILLOW (PIL) ANIMATED GIF & INDEXERROR NOTES (Hinglish):
#
# 1. IndexError: list index out of range kyun aaya?
#    - Jab hum VS Code ka Play (Run) button dabate hain, toh terminal mein koi
#      command-line arguments (image filenames) pass nahi hote.
#    - Is wajah se `sys.argv[1:]` khali ([]) rehta hai, loop nahi chalta, aur
#      `images` list bilkul khali reh jati hai.
#    - Phir `images[0].save(...)` chalane par Python ko 0 index par koi image
#      nahi milti aur `IndexError` aa jata hai.
#
# 2. Isse Run Karne ke 2 Sahi Tarike:
#    - Tarika A (Original CS50P Code - Terminal se run karein):
#      Play button ki jagah terminal mein filenames ke saath run karein:
#      python "12)file_input_output.py" costume1.gif costume2.gif
#    - Tarika B (Fallback Code - Play button se bhi chalega):
#      Agar arguments na diye gaye hon toh default filenames le le, aur agar
#      folder mein images na hon toh `Image.new()` se test images khud bana le.
#
# 3. Output GIF Kaise Kholein (Windows):
#    - File ka naam `costumes.gif` (s ke saath) hai.
#    - Terminal mein `start costumes.gif` likhein ya VS Code ke Explorer sidebar
#      mein `costumes.gif` par click karein.

# =========================================================================
# PART 1: ORIGINAL CS50P CODE (Terminal se arguments dekar chalane ke liye)
# =========================================================================
'''import sys
from PIL import Image

images = []

for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(
    "costumes.gif",
    save_all=True,
    append_images=[images[1]],
    duration=200,
    loop=0
)'''

# =========================================================================
# PART 2: FALLBACK CODE (Play button se bina error chalane ke liye)
# =========================================================================
import os
import sys
from PIL import Image
#
args = sys.argv[1:] if len(sys.argv) > 1 else ["costume1.gif", "costume2.gif"]
#
if not os.path.exists("costume1.gif"):
    Image.new("RGB", (200, 200), "red").save("costume1.gif")
if not os.path.exists("costume2.gif"):
    Image.new("RGB", (200, 200), "blue").save("costume2.gif")
#
images = []
#
for arg in args:
    image = Image.open(arg)
    images.append(image)
#
images[0].save(
    "costumes.gif",
   save_all=True,
    append_images=images[1:],
    duration=200,
    loop=0
 )
print("Done! costumes.gif ban gayi hai.")
