# sayings.py
def main():
    hello("world")
    goodbye("world")

def hello(name):
    print(f"hello, {name}")

def goodbye(name):
    print(f"goodbye, {name}")

if __name__ == "__main__":
    main()


'''
Yahan humne pehle module_sayings.py naam ki ek alag Python file banayi hai jo hamare custom module ki tarah kaam 
karti hai aur iske andar reusable functions (jaise hello aur goodbye) save kiye gaye hain. Iske baad humne apni 
main file 10)cowsay_say.py ke andar from module_sayings import hello likh kar us custom module ko import kiya hai, 
aur saath hi sys module (sys.argv) ka use karke command-line se user ka naam (rakhi) liya hai. Jab hum terminal 
mein python "10)cowsay_say.py" rakhi run karte hain, toh main file sys.argv se naam lekar module_sayings module ke 
hello() function ko pass karti hai aur terminal par output print hota hai.
'''

'''-----------------------------------------------------------------------------------------------------------------
Python mein if __name__ == "__main__": ek safety guard ki tarah kaam karta hai jo decide karta hai ki file ka main 
code kab execute hoga. Jab hum kisi Python file (jaise module_sayings.py) ko seedha terminal se run karte hain, toh 
Python automatically uske special variable __name__ ki value "__main__" set kar deta hai, jisse yeh condition True 
ho jati hai aur main() function chal jata hai. Lekin jab hum usi file ko kisi doosri file (jaise 10)cowsay_say.py) 
mein import karte hain, toh __name__ ki value us module ka naam ban jati hai aur if condition False hone ke karan 
module ka test code apne aap run nahi hota—sirf wahi function chalta hai jise hum call karte hain.
---------------------------------------------------------------------------------------------------------------'''