################# ATM banking Stimulator #############################

'''-----------------------------------------------------------------------------------------------------------------
ATM Banking Simulator ek Python-based project hai jo real ATM machine ki basic working ko simulate karta hai. Is 
project mein user apna account balance check kar sakta hai, paise deposit aur withdraw kar sakta hai aur apni 
transaction history dekh sakta hai. Program user ko ek menu show karta hai, jisme different banking operations ke 
options hote hain. Agar user withdraw karna chahta hai, toh program check karta hai ki account mein sufficient 
balance hai ya nahi. Is project ko banane ke liye hum Python ke concepts jaise variables, loops, functions, 
conditional statements, lists aur exception handling use karenge. Iska main objective Python programming ke through 
basic banking system ki working samajhna hai.
----------------------------------------------------------------------------------------------------------------'''

print("---------- ATM Banking Stimulator ----------------")
x=10000
history=[]

while True:
    choice=int(input("enter from 1 to 5:  1. Check Balance \n 2. Deposit Money \n 3. Withdraw Money \n 4. Transaction History \n 5. Exit \n"))
    

    match choice:
        case 1:
            print("The current bank balence is :-",x)
        case 2:
            y=int(input("enter the amount you want to deposit"))
            if y > 0:
                history.append(f"Deposited: ₹{y}")
                x += y
            else:
                print("Enter a valid amount")
        case 3:
            w=int(input("enter the money you want to withdraw:- "))
            if w>x:
                print("not possible the account have only ",x,"rupees")
            else:
                history.append(f"Withdrawn: ₹{w}")
                x=x-w
        case 4:
            print("Transaction History:")
            for transaction in history:
                print(transaction)
        case 5:
            break

        case _:
            print("Invalid choice")


'''---------------------------------------------------------------------------------------------------------------
ATM Banking Simulator – Code Review (Notes)

Maine ATM project mein while True loop ka use kiya taaki menu baar-baar show ho. match-case se user ki choice 
handle ki. Initial balance ke liye x = 10000 aur transactions store karne ke liye history = [] list banayi. Deposit 
ke liye append() use kiya aur withdrawal ke time if w > x condition lagayi taaki balance se zyada paise withdraw 
na ho sakein. Transaction history show karne ke liye for loop use kiya aur break se ATM exit karwaya.

Mistakes & Improvements:
1. Starting mein maine random balance generate kiya tha, lekin ATM ke liye fixed balance x = 10000 better hai.
2. Withdrawal condition mein galti se w > y likha tha, jabki y deposit amount tha. Correct condition w > x hai, 
kyunki x current balance hai.
3. Negative amount deposit ya withdraw nahi hona chahiye. Iske liye amount > 0 condition lagani chahiye.
4. Agar transaction history empty hai toh No transactions yet print karna chahiye.
5. Invalid menu choice handle karne ke liye case _ use kiya.

Concepts Learned: while True, match-case, if-else, list, append(), for loop, break and conditional validation.
'''