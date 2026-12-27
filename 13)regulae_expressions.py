# REGULAR EXPRESSIONS (re LIBRARY) NOTES (Hinglish):
#
# 1. Regular Expressions (Regex) kya hain?
#    Regex special text patterns hote hain jinse hum kisi string (jaise email,
#    phone number, URL) ke format ko validate (check), search, ya clean karte
#    hain. Python mein iske liye built-in `re` module import karte hain.
#
# 2. Zaroori Regex Symbols:
#    - r"..." : Raw string (Python ko batata hai ki backslash \ ko special
#               escape character na maane, seedha regex pattern ki tarah padhe).
#    - .      : Newline ke alawa koi bhi single character.
#    - *      : 0 ya usse zyada baar repetition.
#    - +      : 1 ya usse zyada baar repetition (kam se kam 1 hona zaroori).
#    - ?      : 0 ya 1 baar (optional part ke liye).
#    - ^      : String ki bilkul starting match karta hai.
#    - $      : String ka bilkul end match karta hai.
#    - []     : Allowed characters ka set (jaise [a-zA-Z0-9_]).
#    - [^...] : Negated set (in characters ke alawa kuch bhi, jaise [^@]).
#    - \w     : Koi bhi word character (letters, numbers, underscore _).
#    - \d     : Koi bhi digit (0-9).
#    - \s     : Koi bhi whitespace (space, tab).
#    - \.     : Asli dot (.) match karne ke liye backslash lagate hain.
#    - (...)  : Grouping (multiple characters ko ek saath group karne ke liye).
#
# 3. Important Function & Flag:
#    - re.search(pattern, string, flags=0) : String mein pattern dhundhta hai;
#      agar mil jaye toh match object return karta hai, warna None.
#    - re.IGNORECASE : Capital aur small letters (uppercase/lowercase) dono ko
#      ek jaisa maan kar match karta hai.


######################################################################################################################

# str.endswith() NOTES (Hinglish):
#
# 1. Kya hai .endswith()?
#    Yeh Python ka built-in string method hai jo check karta hai ki koi
#    string kisi specific suffix (aakhiri text) par khatam ho rahi hai ya nahi.
#    Yeh sirf True ya False return karta hai.
#
# 2. Khaas Baatein:
#    - Case-sensitive hota hai: "MALAN@HARVARD.EDU".endswith(".edu") False
#      dega, isliye pehle .lower() lagana padta hai.
#    - Multiple options (Tuple): Ek saath kai endings check karne ke liye
#      tuple pass kar sakte hain, jaise filename.endswith((".gif", ".png")).
#
# 3. CS50P Lecture 7 mein iska Context (Regex se pehle):
#    David Malan pehle .split("@") aur .endswith(".edu") se email validate
#    karke dikhate hain, lekin isme flaw yeh hai ki "malan@.edu" jaisa galat
#    email bhi Valid ho jata hai (kyunki "@" ke baad domain name nahi hai).
#    Isi limitation ki wajah se hum Regular Expressions (re.search) use karte hain.
'''
email = input("What's your email? ").strip()

username, domain = email.split("@")

if username and domain.endswith(".com"):
    print("Valid")
else:
    print("Invalid")'''


# ================================================================================================================
# PYTHON `re` LIBRARY HIGHLIGHTS (QUICK REVISION NOTES)
# ================================================================================================================
#
# 1. Raw String (r"..."):
#    - Regex patterns mein hamesha r"..." lagayein taaki Python backslash (\)
#      ko escape character na samjhe, seedha regex pattern ki tarah padhe.
#
# 2. 4 Main Functions:
#    - re.search(pattern, string)    -> Poori string mein pattern dhundhta hai
#                                       (pehle match par Match object, warna None).
#    - re.match(pattern, string)     -> Sirf string ki STARTING mein check karta hai.
#    - re.fullmatch(pattern, string) -> POORI string shuru se end tak match honi chahiye.
#    - re.sub(pattern, repl, string) -> Pattern match karke naye text (`repl`)
#                                       se replace kar deta hai.
#
# 3. Most Used Symbols:
#    - ^  /  $         -> String ka START aur END (exact validation ke liye zaroori).
#    - +  /  *  /  ?   -> 1+ baar, 0+ baar, aur optional (0 ya 1 baar).
#    - \w / \d / \s    -> Word char (letters, digits, _), Digit (0-9), aur Space.
#    - \.              -> Asli dot (.) match karne ke liye backslash lagana zaroori hai.
#    - (...)           -> Capturing group: data capture karta hai (matches.group(1)
#                         se bahar nikalne ke liye).
#    - (?:...)         -> Non-capturing group: sirf group karta hai, capture nahi karta.
#
# 4. Key Flag & Operator:
#    - re.IGNORECASE   -> Capital aur small letters (UPPER/lower) ek jaisa maanta hai.
#    - := (Walrus)     -> Ek hi line mein match store aur check karne ke liye:
#                         if matches := re.search(r"^(.+), *(.+)$", name):
#                             name = matches.group(2) + " " + matches.group(1)

# https://docs.python.org/3/library/re.html#regular-expression-syntax -- documentation
# ============================================================================================================


import re

# ==============================================================================
# re.search() NOTES (Hinglish)
# ==============================================================================

# 1. re.search() kya karta hai?
# - Yeh poori string ko left se right scan karta hai aur pattern ka FIRST match dhundhta hai.
# - Agar pattern mil jata hai, toh ek 'Match' object return karta hai (jo True ki tarah behave karta hai).
# - Agar pattern nahi milta, toh 'None' return karta hai (jo False ki tarah behave karta hai).

# 2. Syntax:
# re.search(pattern, string, flags=0)
# - pattern: Regex pattern (hamesha raw string r"..." use karein taaki \n ya \w confuse na ho).
# - string: Jis text mein search karna hai.
# - flags: Optional settings jaise re.IGNORECASE (capital/small letters ignore karne ke liye).

# 3. Important Rule (AttributeError se bachne ke liye):
# - Direct matches.group() call karne se pehle hamesha check karein ki match mila hai ya nahi (if statement ya walrus := se).
# - Agar match None hua aur aapne .group() call kiya, toh AttributeError aa jayega.

# 4. Example with Walrus Operator (:=) & Capturing Groups (...):
'''email = "  David@Harvard.EDU  ".strip()

# ^ = start of string, $ = end of string
# (\w+) = capturing group jo letters/numbers/underscore ko pakad kar group() mein save karta hai
if matches := re.search(r"^(\w+)@(\w+)\.edu$", email, re.IGNORECASE):
    print("Valid Email!")
    print("Full match:", matches.group(0))   # group(0) ya group() poora matched text deta hai -> David@Harvard.EDU
    print("Username:", matches.group(1))     # group(1) pehle (...) ka data deta hai -> David
    print("Domain:", matches.group(2))       # group(2) dusre (...) ka data deta hai -> Harvard
else:
    print("Invalid Email!")'''

# 5. Match Object ke kaam ke methods:
# - matches.group(0) / matches.group() -> Poora matched substring deta hai
# - matches.group(n)                   -> n-th bracket (...) ke andar ka captured text deta hai
# - matches.groups()                   -> Saare captured groups ka tuple deta hai -> ('David', 'Harvard')
# - matches.start()                    -> Match kis index se shuru hua
# - matches.end()                      -> Match kis index par khatam hua
# - matches.span()                     -> (start, end) index ka tuple deta hai

# 6. Quick Difference (re.search vs others):
# - re.search()    -> Poori string mein kahin bhi FIRST match dhundhta hai.
# - re.match()     -> Sirf string ke START mein check karta hai.
# - re.fullmatch() -> Poori string exact pattern se match honi chahiye.
# - re.findall()   -> Saare matches ki ek Python list return karta hai.

# ==========================================
# PYTHON REGEX (re module) - DOT (.) & OTHER SYMBOLS NOTES
# ==========================================

import re

# 1. DOT (.) METACHARACTER
# ------------------------
# '.' ka matlab hota hai "any single character" (koi bhi ek character),
# EXCEPT newline (\n).
# Example: r"c.t" match karega "cat", "cot", "c9t", "c@t", etc.
# Lekin "ct" (0 characters) ya "caat" (2 characters) ko match nahi karega.

# Agar aapko literally actual dot (full stop) match karna hai (jaise .com ya .edu me),
# toh backslash lagana padta hai: r"\."
# Example: r".+@.+\.edu" -> kisi bhi character(s) ke baad @, phir character(s), aur end me '.edu'


# 2. REPETITION QUANTIFIERS (Kitni baar repeat hoga)
# --------------------------------------------------
# * (Asterisk) : 0 or more repetitions (0 ya usse zyada baar)
#   Example: r"ab*c" -> "ac", "abc", "abbc", "abbbc" sab match honge.

# + (Plus)     : 1 or more repetitions (kam se kam 1 baar hona zaroori hai)
#   Example: r"ab+c" -> "abc", "abbc" match honge, lekin "ac" match NAHI hoga.

# ? (Question) : 0 or 1 repetition (optional hai - ya toh 0 baar ya 1 baar)
#   Example: r"colou?r" -> "color" aur "colour" dono match honge.

# {m}          : Exactly 'm' repetitions
#   Example: r"\d{4}" -> exactly 4 digits (e.g., "2026")

# {m,n}        : 'm' se lekar 'n' repetitions tak
#   Example: r"\d{2,4}" -> 2, 3, ya 4 digits match honge.


# 3. ANCHORS (Start aur End check karne ke liye)
# ----------------------------------------------
# ^ (Caret)    : String ke START me match karta hai.
#   Example: r"^Hello" -> string "Hello" se hi shuru honi chahiye.

# $ (Dollar)   : String ke END me match karta hai.
#   Example: r"world$" -> string "world" par hi khatam honi chahiye.

# Note: ^ aur $ ek saath use karne se poori string exact pattern me honi chahiye.
# Example: r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.com$"


# 4. CHARACTER SETS & NEGATION
# ----------------------------
# [] (Square Brackets) : Andar diye gaye characters me se koi bhi EK match karega.
#   Example: r"[aeiou]" -> koi bhi ek vowel match karega.
#   Example: r"[a-zA-Z0-9_]" -> koi bhi letter, number, ya underscore.

# [^...] (Complemented Set) : Brackets ke andar sabse pehle '^' lagane se "NOT" ban jata hai.
#   Example: r"[^@]" -> '@' ko chhod kar koi bhi character match karega.


# 5. SHORTCUT CHARACTER CLASSES
# -----------------------------
# \d : Any decimal digit (0-9) -> same as [0-9]
# \D : NOT a decimal digit -> same as [^0-9]
# \w : Any word character (letters, digits, underscore) -> same as [a-zA-Z0-9_]
# \W : NOT a word character
# \s : Any whitespace character (space, tab \t, newline \n)
# \S : NOT a whitespace character


# 6. GROUPING & OR OPERATOR
# -------------------------
# (...) : Grouping ke liye aur match.group() se value extract karne ke liye.
# |     : OR operator (ya toh left wala pattern ya right wala).
#   Example: r"\.(com|edu|org|in)$" -> end me .com, .edu, .org, ya .in hona chahiye.


# 7. RAW STRINGS (r"...") KYUN USE KARTE HAIN?
# --------------------------------------------
# Python me backslash (\) escape sequence hota hai (jaise \n, \t).
# Regex pattern se pehle 'r' (e.g., r"\d+") lagane se Python backslash ko
# literally treat karta hai aur directly regex engine ko bhejta hai.


# 8. PRACTICAL EXAMPLE (Email Validation)
# ---------------------------------------
'''email = "student123@university.edu"
'''
# Pattern breakdown:
# ^[\w.]+  -> start me 1 ya zyada word chars ya dots
# @        -> ek '@' symbol
# \w+      -> domain name (1 ya zyada word chars)
# \.edu$   -> literally '.edu' par string khatam ho
'''if re.search(r"^[\w.]+@\w+\.edu$", email, re.IGNORECASE):
    print("Valid .edu email")
else:
    print("Invalid email")'''

# ==========================================
# REGEX ME HAR BAAR r"..." KYUN LIKHTE HAIN? ( Notes)
# ==========================================

# 1. ASLI PROBLEM KYA HAI?
# -----------------------
# Normal Python strings ("...") me backslash (\) ka ek special kaam hota hai:
# Jaise "\n" ka matlab New Line aur "\t" ka matlab Tab hota hai.
#
# Lekin Regex me backslash (\) ka use symbols ko bachane (escape) ke liye hota hai:
# Jaise "\." (actual dot), "\d" (digit), "\w" (word character).

# 2. r"..." (RAW STRING) KYA KARTA HAI?
# -------------------------------------
# String se pehle 'r' lagane se Python ko message milta hai:
# "Bhai, is string ke andar ke backslash (\) ko apna special meaning mat do,
#  unhe jaisa hai waisa hi seedha Regex engine ke paas bhej do!"

import re

# Bina 'r' ke (Galti hone ka chance):
# Python "\d" ya "\." ko khud samajhne ki koshish karega aur warning ya galat result de sakta hai.
# Bina 'r' ke aapko har baar double backslash lagana padega: "^.+\\.edu$" (jo padhne me mushkil hai).

# 'r' ke saath (Clean & Safe):
'''pattern = r"^.+\.edu$"  # Python '\.' ko chhedega nahi, seedha regex ko dega!
print(re.search(pattern, "student@college.edu"))  # Match!
'''
# 3. EK CHHOTA EXAMPLE DIFFERENCE SAMJHNE KE LIYE:
# ------------------------------------------------
'''print("Hello\nWorld")   # Normal string: '\n' ki wajah se 2 lines me print hoga
print(r"Hello\nWorld")  # Raw string: Literally 'Hello\nWorld' hi print hoga
'''
# 4. KAB 'r' LAGANA ZAROORI NAHI HAI?
# -----------------------------------
# Agar aapke pattern me koi backslash (\) nahi hai (jaise r"cat" ya r"[a-z]+"),
# toh bina 'r' ke bhi kaam chal jayega.
# Lekin best practice yahi hai ki regex me hamesha r"..." likho taaki aadat bani rahe!



# ==========================================
# FINITE STATE MACHINE (FSM) - SIMPLE NOTES
# ==========================================

# 1. FSM KYA HAI?
# ---------------
# Regex andar se ek "Finite State Machine" ki tarah kaam karta hai.
# Yeh string ko LEFT se RIGHT ek-ek character karke check karta hai.
# Agar end me machine "Accepting State" (( )) par rukti hai = MATCH!
# Warna = REJECT (None).

# 2. SIMPLE DIAGRAM (Pattern: r".+@.+\.edu")
# ------------------------------------------
#
#   Start      char         @         char        .edu
#  -----> (S0) ----> (S1) ----> (S2) ----> (S3) -------> ((S4))
#                    |  ^                  |  ^          Accept!
#                    +--+                  +--+
#                  aur chars             aur chars

# 3. DIAGRAM KO KAISE PADHEIN? (Example: "ram@du.edu")
# ----------------------------------------------------
# (S0) : Start yahan se hoga.
# (S1) : 'r' milte hi yahan aaya. Phir 'a', 'm' ke liye yahin loop ghumega.
# (S2) : '@' milte hi yahan jump karega.
# (S3) : 'd' milte hi yahan aaya. Phir 'u' ke liye yahin loop ghumega.
# ((S4)): '.edu' milte hi Double Circle (Accepting State) par pahunch gaya!
#
# Result: String khatam + machine ((S4)) par hai = MATCH!

'''import re

print(re.search(r".+@.+\.edu", "ram@du.edu"))   # Match! ((S4)) tak pahuncha
print(re.search(r".+@.+\.edu", "ram@du.com"))   # None   ((S4)) tak nahi pahuncha
'''

'''email=input("enter your email:- ").strip()
if re.search(r"^[^ ]+@.+\.edu$",email):
    print("valid")
else:
    print("invalid")'''

# ==========================================
# \S vs \S+ IN EMAIL REGEX - HINGLISH NOTES
# ==========================================
email = input("enter your email:- ").strip()

# 1. PURANE CODE ME GALTI KYA THI? (r"^\S@.+\.edu$")
# --------------------------------------------------
# \S  : Iska matlab hai "koi bhi EK (1) non-space character" (jo space na ho).
# Jab aapne r"^\S@" likha, toh Python ne check kiya:
# "Start me sirf 1 character ho aur turant baad '@' aaye."
#
# Isliye:
# - "r@re.edu"     -> valid  (kyunki '@' se pehle sirf 1 char 'r' hai)
# - "rakhi@re.edu" -> invalid (kyunki "rakhi" me 5 chars hain, sirf 1 nahi!)

# 2. SAHI CODE KYA HAI? (r"^\S+@.+\.edu$")
# ----------------------------------------
# '+' lagane se \S+ ban jata hai: "1 ya usse ZYADA non-space characters".
# Ab "rakhi" (5 chars) bhi match ho jayega!

if re.search(r"^\S+@.+\.edu$", email):
    print("valid")
else:
    print("invalid")

# 3. EXTRA TIP (Aur zyada safe pattern):
# --------------------------------------
# Agar aap chahte ho ki koi "rakhi@re@edu.edu" (double @) ya space na daal sake,
# toh yeh pattern best hai:
# r"^[^@\s]+@[^@\s]+\.edu$"
# (Matlab: '@' aur space ko chhod kar koi bhi characters @ se pehle aur baad me)


# ==========================================
# IMAGE REGEX PATTERN BREAKDOWN - NOTES
# ==========================================

import re

# Image ka code:
# (r"^(\w|\s)+@\w+\.edu$", email)

# 1. HAR PART KA MATLAB:
# ----------------------
# ^          : String yahan se START honi chahiye.
# (\w|\s)+   : Group (...) ke andar OR (|) laga hai, aur bahar '+' hai.
#              - \w : Koi bhi word character (a-z, A-Z, 0-9, _)
#              - |  : OR (ya toh left wala ya right wala)
#              - \s : Koi bhi space / whitespace character
#              - +  : Yeh poora group kam se kam 1 ya usse zyada baar repeat hoga.
#              (Matlab: '@' se pehle letters, digits, underscore YA spaces allowed hain!)
# @          : Beech me ek '@' hona zaroori hai.
# \w+        : Domain name me 1 ya zyada word characters (jaise 'harvard' ya 'du').
# \.edu$     : String literally '.edu' par END honi chahiye.

# 2. EXAMPLES (Kya Valid aur Kya Invalid hoga?):
# ----------------------------------------------
print(re.search(r"^(\w|\s)+@\w+\.edu$", "malan@harvard.edu"))      # Valid
print(re.search(r"^(\w|\s)+@\w+\.edu$", "david malan@harvard.edu")) # Valid (beech me space \s allowed hai!)
print(re.search(r"^(\w|\s)+@\w+\.edu$", "malan@cs50.harvard.edu"))  # Invalid (domain me dot '.' allowed nahi hai)

# 3. SHORTCUT TIP:
# ----------------
# (\w|\s)+ ko aap square brackets me short karke [\w\s]+ bhi likh sakte hain.
# Dono ka kaam bilkul same hai, bas [\w\s]+ capturing group nahi banata.

# ==========================================
# PYTHON REGEX FLAGS -NOTES
# ==========================================

import re

# Flags ko re.search(pattern, string, flags=...) ke 3rd argument me pass karte hain.

# 1. re.IGNORECASE (ya short me re.I) -> SABSE IMPORTANT (CS50P)
# -------------------------------------------------------------
# Yeh uppercase (A-Z) aur lowercase (a-z) ka farq khatam kar deta hai.
# Example: Agar user "MALAN@HARVARD.EDU" daale, toh bhi match ho jayega!

email = "RAKHI@RE.EDU"
if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):
    print("Valid (Case ignore kiya gaya!)")  # Match!


# 2. re.MULTILINE (ya short me re.M)
# ----------------------------------
# Normal regex me '^' sirf poori string ke start me aur '$' poori string ke end me dekhta hai.
# Lekin re.MULTILINE lagane par '^' aur '$' HAR NAYI LINE (\n) ke start aur end par kaam karte hain.

text = "Line 1: hello\nLine 2: world"
print(re.findall(r"^Line \d", text, re.MULTILINE))  # ['Line 1', 'Line 2'] dono milenge!


# 3. re.DOTALL (ya short me re.S)
# -------------------------------
# Normal regex me '.' (dot) newline (\n) ko chhod kar sab match karta hai.
# re.DOTALL lagane par '.' newline (\n) ko bhi match karne lagta hai!

multi_text = "Start\nEnd"
print(re.search(r"Start.End", multi_text))             # None (kyunki beech me \n hai)
print(re.search(r"Start.End", multi_text, re.DOTALL))  # Match! (ab '.' ne \n ko bhi match kiya)


# 4. EK SAATH MULTIPLE FLAGS KAISE LAGAYEIN?
# ------------------------------------------
# Bitwise OR '|' operator use karke aap 2 ya zyada flags ek saath laga sakte hain:
re.search(r"^hello.*world$", "HELLO\nWORLD", re.IGNORECASE | re.DOTALL)

# ==========================================
# OFFICIAL HTML5 EMAIL REGEX BREAKDOWN - NOTES
# ==========================================

# Image ka poora pattern:
# ^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$

# ISSE 4 SIMPLE HISSON ME TOD KAR SAMJHO:

# ------------------------------------------
# PART 1: USERNAME (@ se pehle ka hissa)
# ^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+
# ------------------------------------------
# ^       : String yahan se start hogi.
# [...] + : Square brackets ke andar jitne bhi letters (a-z, A-Z), numbers (0-9),
#           aur special symbols (. ! # $ % & ' * + / = ? ^ _ ` { | } ~ -) diye hain,
#           unme se koi bhi 1 ya zyada characters allowed hain.

# ------------------------------------------
# PART 2: '@' SYMBOL
# @
# ------------------------------------------
# Username ke turant baad ek '@' hona zaroori hai.

# ------------------------------------------
# PART 3: MAIN DOMAIN NAME (jaise 'harvard' ya 'gmail')
# [a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?
# ------------------------------------------
# [a-zA-Z0-9]       : Domain ka pehla character letter ya number hona chahiye (hyphen '-' nahi).
# (?: ... )?        : Non-capturing optional group (ya toh 0 baar ya 1 baar).
# [a-zA-Z0-9-]{0,61}: Beech me 0 se 61 tak letters, numbers ya hyphen (-) aa sakte hain.
# [a-zA-Z0-9]       : Aakhiri character bhi letter ya number hona chahiye (hyphen '-' par end nahi ho sakta).
# (Total max length = 1 + 61 + 1 = 63 characters, jo domain name ka standard rule hai!)

# ------------------------------------------
# PART 4: DOT AUR SUBDOMAINS / TLD (jaise '.edu' ya '.cs50.harvard.edu')
# (?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$
# ------------------------------------------
# \.                : Ek literal dot (.) aayega.
# [a-zA-Z0-9]...    : Dot ke baad wahi Part 3 wala domain rule repeat hoga.
# (...)*            : '*' ka matlab yeh '.something' wala hissa 0 ya zyada baar aa sakta hai
#                     (jaise .edu, ya .co.in, ya .cs50.harvard.edu).
# $                 : String yahin par khatam honi chahiye.

# ==========================================
# CS50P TAKEAWAY (David Malan ka Message):
# ==========================================
# Khud itna bada regex likhne ke bajay, real-world projects me log
# bani-banayi libraries (jaise 'email-validator' ya 'validators') use karte hain!


# ==========================================
# re.match() IN PYTHON - NOTES
# ==========================================

import re

# 1. re.match() KYA KARTA HAI?
# ----------------------------
# Yeh sirf string ke START (index 0) se pattern match karta hai.
# Aapko pattern me '^' lagane ki zaroorat nahi padti — yeh by-default start se hi check karta hai!
# Lekin yeh string ke END ko check NAHI karta (end me extra text ho toh bhi match ho jayega).

text = "CS50P is awesome!"

print(re.match(r"CS50P", text))      # Match! (kyunki string 'CS50P' se hi start ho rahi hai)
print(re.match(r"awesome", text))    # None!  (kyunki 'awesome' beech/end me hai, start me nahi)

# 2. TEENO MAIN FUNCTIONS KA DIFFERENCE (CS50P):
# ----------------------------------------------
# re.search(pattern, string)    -> Poori string me KAHIN BHI (start, middle, end) dhoondhta hai.
# re.match(pattern, string)     -> Sirf string ke START se match karta hai (end me kuch bhi ho sakta hai).
# re.fullmatch(pattern, string) -> Poori string START se lekar END tak exact match honi chahiye (^...$ jaisa).

sample = "ram@du.edu is my email"

print(re.search(r"\w+@\w+\.edu", sample))     # Match! (kahin bhi mil gaya)
print(re.match(r"\w+@\w+\.edu", sample))      # Match! (kyunki start me mil gaya, baad ka text ignore kiya)
print(re.fullmatch(r"\w+@\w+\.edu", sample))  # None!  (kyunki poori string sirf email nahi hai)

# 3. SYNTAX & MATCH OBJECT:
# -------------------------
# Syntax: re.match(pattern, string, flags=0)
# Match milne par <re.Match object> return karta hai, aur nahi milne par None.

m = re.match(r"(\w+)@(\w+\.edu)", "rakhi@re.edu")
if m:
    print("Full match:", m.group(0))  # rakhi@re.edu
    print("Username:", m.group(1))    # rakhi
    print("Domain:", m.group(2))      # re.edu


# ==========================================
# re.fullmatch() IN PYTHON - NOTES
# ==========================================

import re

# 1. re.fullmatch() KYA KARTA HAI?
# --------------------------------
# Yeh poori string ko START (index 0) se END (last character) tak check karta hai.
# Agar string me aage ya peeche ek bhi extra character hua, toh yeh 'None' return karega.
#
# Short Trick:
# re.fullmatch(r"pattern", text)  ===  re.search(r"^pattern$", text)
# (Dono bilkul ek hi kaam karte hain!)

# 2. EMAIL VALIDATION EXAMPLE:
# ----------------------------
# Dekho yahan pattern me '^' aur '$' nahi lagaya hai, phir bhi exact check hoga:
pattern = r"\w+@\w+\.edu"

print(re.fullmatch(pattern, "rakhi@re.edu"))          # Match! (poori string exact pattern me hai)
print(re.fullmatch(pattern, "rakhi@re.edu extra"))    # None!  (end me extra text aa gaya)
print(re.fullmatch(pattern, "my email rakhi@re.edu")) # None!  (start me extra text aa gaya)

# 3. KAB USE KARNA BEST HAI?
# --------------------------
# Jab aap user ka input validate kar rahe ho — jaise:
# - Email ID check karna
# - 10-digit Mobile Number check karna: re.fullmatch(r"\d{10}", phone)
# - PIN Code check karna: re.fullmatch(r"\d{6}", pincode)

pincode = "136027"
if re.fullmatch(r"\d{6}", pincode):
    print("Valid 6-digit PIN code!")
else:
    print("Invalid PIN code!")

# ==========================================
# CLEANING UP USER INPUT (CS50P) - NOTES
# ==========================================

# PROBLEM:
# User ne apna naam ulta daal diya: "Malan, David" (ya bina space ke "Malan,David")
# Hamein ise seedha karna hai: "David Malan"

name = input("What's your name? ").strip()

# ------------------------------------------
# METHOD 1: Parentheses (...) & matches.group()
# ------------------------------------------
# Parentheses (...) se hum pattern ke hisson ko "capture" (save) karte hain.
# - matches.group(0) -> Poori match hui string ("Malan, David")
# - matches.group(1) -> Pehle (...) bracket ka data ("Malan")
# - matches.group(2) -> Doosre (...) bracket ka data ("David")

# Pattern breakdown:
# ^(.+)  -> Start se comma tak sab kuch Group 1 me save karo (Last name)
# ,      -> Beech me comma (ise group me nahi rakha kyunki hamein comma nahi chahiye)
#  *     -> Comma ke baad 0 ya zyada spaces (taaki "Malan,David" aur "Malan,   David" dono chalein)
# (.+)$  -> Baaki bacha hua end tak Group 2 me save karo (First name)

matches = re.search(r"^(.+), *(.+)$", name)
if matches:
    last, first = matches.groups()       # Dono groups ek saath unpack ho gaye
    name = f"{first} {last}"             # Order palat diya: "David Malan"

print(f"hello, {name}")

# ------------------------------------------
# METHOD 2: WALRUS OPERATOR (:=) KE SAATH (CS50P Short Style)
# ------------------------------------------
# ':=' ka matlab hai: pehle value assign karo (matches = ...) aur saath hi 'if' me check bhi kar lo!
# Isse 1 line bach jati hai:

if matches := re.search(r"^(.+), *(.+)$", name):
    name = f"{matches.group(2)} {matches.group(1)}"

print(f"hello, {name}")


# ==========================================
# IMAGE CODE EXPLANATION (format.py) - NOTES
# ==========================================

import re

# Line 1: User se naam input lo aur aage-peeche ke extra spaces (.strip()) hata do.
# Example input: "Malan, David"
name = input("What's your name? ").strip()

# Line 2: Regex se naam me comma (,) aur do hisse dhoondho:
# ^(.+)  -> Start se comma tak ka hissa Group 1 me save hoga (e.g., "Malan")
# ,      -> Beech me ek comma aur ek space (, ) hona chahiye
# (.+)$  -> Space ke baad end tak ka hissa Group 2 me save hoga (e.g., "David")
matches = re.search(r"^(.+), (.+)$", name)

# Line 3: Check karo ki kya pattern match hua? (Agar user ne seedha "David Malan" likha toh matches = None hoga)
if matches:
    # Line 4: matches.groups() dono captured brackets ka data ek tuple ("Malan", "David") me deta hai,
    # jise hum seedha 'last' aur 'first' variables me unpack kar rahe hain.
    last, first = matches.groups()
    
    # Line 5: Order palat kar sahi format me naam bana do ("David Malan").
    name = f"{first} {last}"

print(f"hello, {name}")

# ==========================================
# EK CHHOTI LIMITATION (Image wale code me):
# ==========================================
# Image me r"^(.+), (.+)$" likha hai — isme comma ke baad EXACTLY 1 space zaroori hai.
# Agar user bina space ke "Malan,David" likhega, toh match nahi hoga!
# Fix: Comma ke baad '*' laga do -> r"^(.+), *(.+)$" (ab 0 ya zyada spaces dono chalenge).

'''
# ==========================================
# WALRUS OPERATOR (:=) - 2ND LINE NOTES
# ==========================================
name = input("What's your name? ").strip()

# IMAGE KI 2ND LINE:
# if matches := re.search(r"^(.+), *(.+)$", name):

# 1. IS LINE KA MATLAB KYA HAI?
# -----------------------------
# Normally hum 2 alag lines likhte the:
#   matches = re.search(r"^(.+), *(.+)$", name)   # Line A: Value save ki
#   if matches:                                    # Line B: Check kiya ki match hua ya nahi
#
# Walrus Operator (:=) in dono lines ko jod kar EK line bana deta hai!
# - Pehle right side wala 're.search(...)' chalega aur result 'matches' me save hoga.
# - Phir turant 'if' check karega ki 'matches' True (Match object) hai ya False (None).

# 2. WALRUS OPERATOR (:=) KYUN KEHTE HAIN?
# ----------------------------------------
# Kyunki ':=' ko side se dekhne par yeh Walrus jaanwar ki aankhon (:) aur daanton (=) jaisa dikhta hai!
# Kaam: "Assign AND Check" ek saath karna.

if matches := re.search(r"^(.+), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)

print(f"hello, {name}")

# Why not '=' inside 'if'?
# --------------------------
# if matches = re.search(...):   -> SyntaxError! (Python 'if' ke andar '=' allowed nahi karta)
# if matches == re.search(...):  -> Yeh compare karta hai, value save nahi karta.
# if matches := re.search(...):  -> Valid! (Value save bhi karta hai aur True/False check bhi)

'''

# ==========================================
# .removeprefix() IN PYTHON -NOTES
# ==========================================

# 1. KYA KARTA HAI?
# -----------------
# Agar string ke START me exact wahi text hai jo aapne diya hai,
# toh yeh use kaat kar hata deta hai.
# Agar start me woh text nahi hai, toh string ko bina chhede waise hi return kar deta hai.

url = "https://twitter.com"
username = url.removeprefix("https://twitter.com")
print(username)  # Output: davidjmalan

# 2. .replace() SE BETTER KYUN HAI?
# ---------------------------------
# .replace() string me KAHIN BHI (beech ya end me) se text hata deta hai.
# .removeprefix() SIRF START se hatata hai (isliye safe hai):
text = "https://twitter.com"
print(text.removeprefix("https://twitter.com"))  # Sirf shuru wala hatega: 'https://twitter.com'

# 3. ISKI LIMITATION (Regex kyun chahiye?):
# -----------------------------------------
# Yeh sirf EK exact prefix hata sakta hai.
# Agar user "http://twitter.com" ya "https://twitter.com" daal de,
# toh .removeprefix("https://twitter.com") kaam nahi karega!
# Isliye flexible patterns ke liye hum re.sub() ya re.search() use karte hain.

# BONUS: End se hatane ke liye .removesuffix() hota hai:
file = "notes.py"
print(file.removesuffix(".py"))  # Output: notes


# ==========================================
# EXTRACTING INFO FROM USER INPUT (twitter.py) - NOTES
# ==========================================

import re

# GOAL:
# User apna Twitter/X profile URL daalega (jaise "https://twitter.com"
# ya "http://twitter.com" ya "https://twitter.com").
# Hamein usme se sirf USERNAME ("davidjmalan") extract karna hai!

url = input("URL: ").strip()

# ------------------------------------------
# METHOD 1: re.sub() (Find & Replace / Delete)
# ------------------------------------------
# Syntax: re.sub(pattern, repl, string, count=0, flags=0)
# Kaam: String me 'pattern' dhoondho aur use 'repl' (empty string "") se replace kar do!
#
# Pattern breakdown:
# ^(https?://)?  -> Start me "http://" ya "https://" optional (?) hai
# (www\.)?       -> Uske baad "www." bhi optional (?) hai
# twitter\.com/  -> Literally "https://twitter.com" hona zaroori hai

username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
print(f"Username: {username}")

# PROBLEM WITH re.sub():
# Agar user ne galat URL daala (jaise "https://google.com"),
# toh re.sub() kuch replace nahi karega aur poora Google URL hi print kar dega!

# ------------------------------------------
# METHOD 2: re.search() + Non-Capturing Group (?:...) [BEST & SAFE]
# ------------------------------------------
# Isme hum validate bhi karte hain ki URL twitter.com ka hi ho, aur username capture karte hain:
#
# (?:...) -> Non-Capturing Group: Yeh brackets sirf '?' lagane ke liye hain,
#            inhone apna data save nahi kiya taaki username seedha group(1) me aaye!
# ([a-z0-9_]+) -> Asli Capturing Group (Group 1): Twitter username letters, numbers, '_' ka hota hai.

if matches := re.search(r"^(?:https?://)?(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE):
    print(f"Username: {matches.group(1)}")
else:
    print("Invalid Twitter URL")


# ==========================================
# '^' (CARET) SYMBOL IN REGEX - NOTES
# ==========================================
# 1. BAHAR (ANCHOR - START OF STRING):
# ------------------------------------
# Pattern sirf string ke BILKUL START se match hona chahiye.
print(re.search(r"^hello", "hello world"))     # Match! (start me 'hello' hai)
print(re.search(r"^hello", "say hello"))       # None!  (start me 'say' hai)

# 2. SQUARE BRACKETS KE ANDAR (NEGATION / NOT):
# ---------------------------------------------
# [^...] ke andar '^' ka matlab "ye characters NAHI chahiye".
print(re.search(r"^[^@]+$", "rakhi@re.edu"))  # None!  ('@' allowed nahi hai)
print(re.search(r"^[^@]+$", "rakhi.edu"))     # Match! ('@' nahi hai)

# 3. re.MULTILINE KE SAATH:
# -------------------------
# Har nayi line (\n) ke start ko bhi check karta hai.
print(re.findall(r"^hi", "hi\nhi", re.MULTILINE))  # ['hi', 'hi']
'''
# ==========================================
# re.split() AND re.findall() - NOTES
# ==========================================

import re

# ------------------------------------------
# 1. re.split(pattern, string, maxsplit=0)
# ------------------------------------------
# Kaam: Normal .split() sirf ek fixed character (jaise ',') par todta hai.
#       re.split() ek saath MULTIPLE separators (comma, space, slash, etc.)
#       par string ko tod kar ek LIST bana deta hai!

data = "apple, banana; mango/grapes   orange"

# Pattern: r"[,;/\s]+" -> comma, semicolon, slash, ya 1+ spaces jahan bhi milein, wahan se tod do!
fruits = re.split(r"[,;/\s]+", data)
print("Split list:", fruits)  # ['apple', 'banana', 'mango', 'grapes', 'orange']

# maxsplit example (sirf pehle 2 splits karne hon toh):
print(re.split(r"\s+", "one two three four", maxsplit=2))  # ['one', 'two', 'three four']


# ------------------------------------------
# 2. re.findall(pattern, string, flags=0)
# ------------------------------------------
# Kaam: re.search() sirf PEHLA match pakad kar ruk jata hai.
#       re.findall() poori string me se SAARE matches nikal kar ek LIST me de deta hai!
#       (Agar koi match nahi mila, toh empty list [] return karta hai — None nahi!)

text = "My numbers are 9876543210 and 9123456789, PIN is 136027."

# Saare 10-digit mobile numbers nikalo:
mobiles = re.findall(r"\b\d{10}\b", text)
print("Mobiles:", mobiles)  # ['9876543210', '9123456789']

# Saare numbers (kitne bhi digits ke) nikalo:
all_nums = re.findall(r"\d+", text)
print("All numbers:", all_nums)  # ['9876543210', '9123456789', '136027']

# IMPORTANT RULE (Capturing Groups ke saath):
# Agar pattern me (...) group laga hai, toh re.findall() sirf group ke andar ka data return karega!
emails = "Contact a@du.edu or b@harvard.edu"
domains = re.findall(r"\w+@(\w+\.edu)", emails)
print("Domains only:", domains)  # ['du.edu', 'harvard.edu']
'''