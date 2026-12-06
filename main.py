print("mobile money fee caculator")
amount=float(input("enter transfer amount (ghc¢) : "))
if amount <= 0:
   print("error: ,insufficient funds")
else:
  if amount <= 100:
     fee = amount* 0.01
     category= ("category 1 (low)")
  elif amount <= 1000:
      fee = 5.00
      category= ("category 2 (medium")
  else:
       fee= 10.00
       category= ("category 3 (high)")

same_network = input("Is the reciepient on the same network? (yes/no): "). strip()
if same_network== "no" and amount > 500:
   fee = fee + 3.00
   print("cross network fee added.")

elif same_network == "no":
     print ("standard off_network fee applied.")

else:
    print("same network transfer.")
    total = amount + fee


print ("----------------------")
print(f"Fee Tier {category}")
print(f"Transfer Fee: Gh¢ {fee:.2f}")
print(f"Total amount: Gh¢ {total:.2f}")
