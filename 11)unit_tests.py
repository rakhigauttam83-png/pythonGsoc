'''-------------------------------------------------------------------------------------------------------------------
Programming mein Unit Testing ka matlab hota hai apne main code ke har ek chhote part (unit)—aksar ek function—ko 
alag-alag inputs dekar test karna ki woh expected result de raha hai ya nahi. Baar-baar khud manually values type 
karke check karne ke bajaye, hum ek alag test file (jaise test_calculator.py) banate hain aur usmein assert keyword 
ya pytest jaise tools ka use karke automated tests likhte hain. Iska sabse bada fayda yeh hai ki agar aap future 
mein apne code mein koi change karte hain aur galti se koi purana function kharab ho jata hai, toh unit test turant 
error pakad kar aapko bata deta hai.
---------------------------------------------------------------------------------------------------------------------'''

#### Assert ###########
''' Python mein assert ka use debugging aur unit testing ke dauran yeh dawa (claim) karne ke liye kiya jata hai ki 
hamare code ka koi specific result bilkul sahi hona chahiye. Jab Python assert condition line par pahunchta hai, 
toh agar woh condition True hoti hai toh program bina kisi rukawat ke chup-chaap aage badh jata hai, lekin agar 
condition False ho jati hai toh Python turant ek AssertionError throw karta hai (jiske saath hum apna custom error 
message bhi likh sakte hain). Unit tests likhte waqt iska sabse zyada istemal hota hai—jaise assert square(2) == 4 
likh kar hum check karte hain ki hamara function wahi output de raha hai jiski humein umeed thi.'''

def main():
    x=int(input("enter the number"))
    square(x)

def square(n):
    return n * n

# Agar condition True hai, toh kuch print nahi hoga aur code aage badhega
'''assert square(2) == 4

# Agar condition False hai, toh AssertionError aayega
assert square(3) == 10 

if __name__=="__main__":
    main()'''

'''-----------------------------------------------------------------------------------------------------------------
Jab Python is file ko run karta hai, toh woh pehle main() aur square() functions ko memory mein define karta hai 
aur phir top-level assert lines par aata hai—assert square(2) == 4 pass ho jata hai, lekin assert square(3) == 10 
fail ho jata hai kyunki 3 * 3 ka result 9 hota hai, 10 nahi. Is failure ki wajah se Python yahin AssertionError 
raise karke execution rok deta hai, isliye if __name__ == "__main__": main() kabhi run nahi ho pata aur user se 
input bhi nahi manga jata. Saath hi, agar main() chal bhi jata toh square(x) ka result print() na karne ki wajah se 
screen par dikhta nahi, isliye real projects mein assert tests ko main file ke andar rakhne ke bajaye ek alag test 
file mein likhna best practice hoti hai.
--------------------------------------------------------------------------------------------------------------------'''

## PYTEST ## 
'''----------------------------------------------------------------------------------------------------------------
Python mein pytest ek aisa tool hai jo testing ko bahut aasaan aur fast bana deta hai. Normal assert statements use 
karne par jahan pehla error aate hi program crash ho jata hai aur humein baar-baar try-except likhna padta hai, 
wahin pytest khud hi test_ se shuru hone wali files aur functions ko dhoondh kar sabhi test cases ko ek saath run 
karta hai. Agar koi test fail hota hai, toh yeh terminal par lal (red) rang mein detailed report dikhata hai ki 
expected value kya thi aur actual output kya aaya, jabki saare tests pass hone par hara (green) rang dikhata hai. 
Ise use karne ke liye pehle terminal mein pip install pytest se install karna padta hai, aur phir pytest 
test_file.py command chalakar tests run kiye jaate hain.
-------------------------------------------------------------------------------------------------------------------'''

# ============================================================
# WHY USE PYTEST INSTEAD OF MANUAL TRY-EXCEPT IN TEST FILES?
# ============================================================

# 1. No Repetitive Code (Boilerplate):
#    - Normal try-except mein har ek test case ke liye baar-baar try, except AssertionError,
#      aur print() likhna padta hai, jisse code bahut lamba aur messy ho jata hai.
#    - pytest mein sirf simple 'assert' lines likhni hoti hain (zero extra code).

# 2. Detailed Error Reports:
#    - try-except mein sirf wahi message print hota hai jo aapne khud likha ho.
#    - pytest fail hone par automatically exact expected vs. actual values dikhata hai
#      (e.g., assert 6 == 9, where 6 = square(3)).

# 3. Auto-Discovery & Execution:
#    - Normal file mein har test function ko manually main() ke andar call karna padta hai.
#    - Terminal mein sirf 'pytest' likhne se yeh khud hi 'test_' se shuru hone wali saari
#      files aur functions ko dhoondh kar ek saath run kar deta hai.

# 4. Easy Exception Testing:
#    - Kisi function mein ValueError ya TypeError aana chahiye ya nahi, yeh try-except se check karna
#      mushkil hai, jabki pytest mein 'with pytest.raises(ValueError):' se 2 line mein ho jata hai.

# ------------------------------------------------------------
# COMPARISON EXAMPLE:
# ------------------------------------------------------------

# ❌ Manual try-except way (Too long):
# try:
#     assert square(2) == 4
# except AssertionError:
#     print("2 squared was not 4")

# ✅ pytest way (Clean & Short):
# def test_square():
#     assert square(2) == 4
#     assert square(3) == 9


##### pip install pytest ######
# docs.pytest.org - documentation 

def main():
    x=int(input("enter the number"))
    square(x)

def square(n):
    return n * n


def test_positive():
    assert square(2) == 4
    assert square(3) == 9  # Note: Agar yahan == 10 likhenge toh pytest fail report dikhayega

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0
# for running write- pytest "11)unit_tests.py" command on terminal


'''----------------------------------------------------------------------------------------------------------------
# ============================================================
# TESTING EXCEPTIONS / ERRORS WITH pytest.raises()
# ============================================================

# 1. Kya Hai pytest.raises()?
#    - Yeh pytest ka ek built-in context manager hai jo check karta hai ki
#      galat (invalid) input dene par hamara function expected error
#      (jaise TypeError ya ValueError) raise kar raha hai ya nahi.

# 2. Kaise Kaam Karta Hai?
#    - Syntax:
#      with pytest.raises(ExpectedError):
#          function_call(invalid_input)
#    - Agar expected error aata hai -> Test PASS ✅ (kyunki humein yahi error chahiye tha).
#    - Agar koi error nahi aata (ya koi doosra error aata hai) -> Test FAIL ❌.

# 3. Zaroori Rule:
#    - Ise use karne ke liye test file ke top par 'import pytest' likhna zaroori hai.

# ------------------------------------------------------------
# CODE EXAMPLES:
# ------------------------------------------------------------

# Example 1: TypeError test karna (jab number ki jagah string pass ho)
# import pytest
# from calculator import square
#
# def test_str():
#     with pytest.raises(TypeError):
#         square("cat")

# Example 2: ValueError test karna (jab galat value pass ho)
# def test_invalid_value():
#     with pytest.raises(ValueError):
#         int("hello")

------------------------------------------------------------------------------------------------------------------'''

# ============================================================
# SIDE EFFECTS (print) VS RETURN VALUES IN UNIT TESTING
# ============================================================

# - Rule: Unit tests (pytest) un functions ko aasani se test karte hain jo
#   kuch value 'return' karte hain, na ki jo sirf screen par 'print()' karte hain.
# - Agar function mein sirf print() likha ho, toh woh 'None' return karta hai,
#   jisse assert hello("David") == "hello, David" fail ho jayega (None != "hello, David").
# - Best Practice: Function se string 'return f"hello, {to}"' karwayein, aur
#   main() function ke andar 'print(hello(name))' likh kar output dikhayein.

# ------------------------------------------------------------
# BRIEF EXPLANATION:
# ------------------------------------------------------------
# 1. Problem (print): Sirf print() karne wala function 'None' return karta hai,
#    jise pytest assert se compare nahi kar sakta (None != "hello, David").
# 2. Solution (hello.py): hello() se value 'return' karwayi gayi hai aur
#    screen par dikhane ke liye main() ke andar 'print(hello(name))' lagaya gaya hai.
# 3. Testing (test_hello.py): test_default() bina input ke "hello, world" check
#    karta hai, aur test_argument() "David" dene par "hello, David" verify karta hai.

# ------------------------------------------------------------
# CODE EXAMPLES (Testable Code + Pytest File):
# ------------------------------------------------------------

# 1. Main File (hello.py):
# def main():
#     name = input("What's your name? ")
#     print(hello(name))
#
# def hello(to="world"):
#     return f"hello, {to}"
#
# if __name__ == "__main__":
#     main()

# 2. Test File (test_hello.py):
# from hello import hello
#
# def test_default():
#     assert hello() == "hello, world"
#
# def test_argument():
#     assert hello("David") == "hello, David"

#################################################################################################################

# --- PYTEST FOLDER & PACKAGE SETUP NOTES ---

# 1. mkdir test:
# Yeh command terminal mein 'test' naam ka ek naya folder (directory) banata hai.
# Jab project bada hota hai, toh saari test files ko ek alag folder mein rakhna best practice hai.

# 2. code test/test_hello.py:
# Yeh command 'test' folder ke andar 'test_hello.py' file banata hai aur VS Code mein open karta hai.
# Pytest ke rule ke hisaab se file ka naam 'test_' se start hona chahiye taaki pytest use khud pehchan le.

# 3. code test/__init__.py:
# Yeh 'test' folder ke andar ek empty '__init__.py' file banata hai.
# Python mein kisi folder ke andar '__init__.py' hone ka matlab hai ki Python us folder ko ek 'Package' maanta hai.
# Isse pytest pure folder ko ek saath scan karke uske andar ki saari test files ko run kar pata hai.

# 4. Pure folder ke tests ek saath kaise run karein?
# Terminal mein bas 'pytest test' likh kar enter karein, pytest is folder ke saare tests chala dega.

