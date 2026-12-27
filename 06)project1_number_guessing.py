'''------------------------------------------------------------------------------------------------------------
Python mein random ek built-in module (library) hai jo program mein random numbers generate karne aur random 
selections lene ke kaam aata hai. Memory bachane ke liye Python ise pehle se load nahi karta, isliye humein sabse 
upar import random likhkar ise apne program mein shamil karna padta hai. Is module ke andar random.randint(1, 100) 
ek aisa function hai jo 1 se lekar 100 ke beech koi bhi ek random integer (whole number) generate karke return karta
hai, aur isme 1 aur 100 dono numbers inclusive hote hain (yaani output mein 1 aur 100 khud bhi aa sakte hain). Har 
baar program run karne par yeh ek naya random number deta hai, jiska upyog games (jaise dice roll, coin toss, ya 
number guessing game) aur simulations banane mein hota hai.

random.randint(a, b) function mein do integer parameters (a aur b) pass kiye jaate hain, jo random number ki range 
tay karte hain. Pehla parameter a lower limit (shuruati number) hota hai aur dusra parameter b upper limit (aakhiri 
number) hota hai, aur yeh dono numbers output mein inclusive hote hain (yaani a <= result <= b). In parameters ke 
liye do zaroori niyam hain: pehla, dono values sirf whole numbers (int) honi chahiye, aur dusra, pehla parameter a 
hamesha dusre parameter b se chhota ya barabar (a <= b) hona chahiye, warna Python ValueError deta hai.
-------------------------------------------------------------------------------------------------------------------
'''

import random
x=random.randint(1,1000)

'''while True:
    
    y=int(input("guess the number (number is b/w 1 tp 1000)"))

    if x==y:
        print("ya hooo! you guess the correct number")
        break
    elif x<y:
        print("the number is too high guess again")
    else:
        print("number is too small guss again")'''

import random

x = random.randint(1, 100)

for attempt in range(7):

    y = int(input("Guess the number (between 1 to 1000): "))

    if x == y:
        print("Yahhooo! You guessed the correct number!")
        break

    elif x < y:
        print("The number is too high. Guess again!")

    else:
        print("The number is too small. Guess again!")

else:
    print("Game Over!")
    print("The correct number was:", x)

'''
Mistakes I Made:
1. Random number ko loop ke andar generate kiya, jis se har baar number change ho raha tha.
2. while True se infinite loop ban raha tha.
3. input ko variable name banaya, jis se built-in input() function overwrite ho gaya.
4. Attempts limit nahi kiye the, isliye range(7) use kiya.
5. break sirf nearest loop ko stop karta hai.

For Loop:
For loop ka use code ko fixed number of times repeat karne ke liye hota hai.
range(5) 0 se 4 tak numbers deta hai.

For-Else:
Else tab execute hota hai jab loop normally complete ho aur break execute na ho.
Agar break execute ho jaye, toh else skip ho jata hai.

Important Keywords:
break - Loop ko stop karta hai.
continue - Current iteration skip karta hai.
range() - Numbers ki sequence generate karta hai.
'''
    