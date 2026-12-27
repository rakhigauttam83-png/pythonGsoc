import cowsay
import sys

if (len(sys.argv))==2:
    cowsay.trex("hello"+sys.argv[1])

'''# say.py
import sys
from module_sayings import hello

if len(sys.argv) == 2:
    hello(sys.argv[1])'''



### COWSAY :-
'''----------------------------------------------------------------------------------------------------------------
cowsay ek simple aur entertaining package hai jo PyPI par available hai aur aksar beginners ko third-party packages 
install aur import karna sikhane ke liye (jaise CS50P mein) use hota hai. Iska kaam sirf itna hai ki yeh aapke text 
ko terminal mein ek cartoon character ke bolte hue style mein dikhata hai. Ise use karne ke liye pehle terminal 
mein pip install cowsay chalakar install karna padta hai, aur phir apne Python code mein import cowsay karke 
cowsay.cow("Hello!") ya cowsay.trex("Hi!") jaise functions call kar sakte hain.
documentation- pypi.org/project/cowsay

cowsay module sirf ek cow dikhane tak seemit nahi hai, balki iske andar trex, dragon, tux, ghostbusters, aur octopus
jaise total 19 built-in characters hote hain, jinhe aap cowsay.char_names likh kar dekh sakte hain. Har character 
ko bulane ke liye uske naam ka function bana hai, jaise cowsay.trex("Hello!"). Agar aap chahte hain ki message 
direct terminal par print hone ke bajaye ek variable mein save ho jaye, toh aap cowsay.get_output_string('tux', 'Hi') 
function ka use kar sakte hain, aur cowsay.draw() se aap apna khud ka custom cartoon design bhi bana sakte hain. 
Iske alawa, aap bina Python file banaye seedha terminal mein cowsay -t "Hi" -c "dragon" likh kar bhi ise chala 
sakte hain, ya phir sys.argv ke saath milakar user ke command-line input ko kisi character se bulwa sakte hain.
-------------------------------------------------------------------------------------------------------------------'''
