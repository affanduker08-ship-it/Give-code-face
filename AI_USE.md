1. Lovable was used to test and build the app:  
   Promt: Here is my Python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number and condition from my code the same. Don't add new features.print("mobile money fee caculator")

amount=float(input("enter transfer amount (ghc¢) : "))  
if amount \<= 0:  
print("error: ,insufficient funds")  
else:  
if amount \<= 100:  
 fee \= amount\* 0.01  
 category= ("category 1 (low)")  
elif amount \<= 1000:  
  fee \= 5.00  
  category= ("category 2 (medium")  
else:  
   fee= 10.00  
   category= ("category 3 (high)")  
same\_network \= input("Is the reciepient on the same network? (yes/no): "). strip()  
if same\_network== "no" and amount \> 500:  
fee \= fee \+ 3.00  
print("cross network fee added.")  
elif same\_network \== "no":  
 print ("standard off\_network fee applied.")  
else:  
print("same network transfer.")  
total \= amount \+ fee  
print ("----------------------")  
print(f"Fee Tier {category}")  
print(f"Transfer Fee: Gh¢ {fee:.2f}")  
print(f"Total amount: Gh¢ {total:.2f}")

2. Gemini was used for the format of the test table   
   Promt : Can you give me a blank template format for the test table in my README.md file? I just need the column structure so I can fill in my own test results.

