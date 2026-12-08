Platform used: clade
Prompt 1: Here is my Python program. Build a simple, mobile-friendly web page that does exactly the same thing. Keep every rule, number and condition from my code the same. Don't add new features. ```python
#the variable amount collects the transfer amount and converts it to a decimal number
#the variable network asks the user if they are sending to a different network
amount = float(input("Transfer amount: "))
network = input("Sending to another network? Yes/No: ")

# any amounts entered that are 0 or below are invalid
# amount over 1000 cedis incur a 1.5% fee. Up to a 1000 cedis incur a 1% fee
if amount <= 0:
    print("Invalid amount")
elif amount > 1000:
    fee = amount * 0.015
else:
    fee =amount * 0.01

#the program only continues with valid amounts,
#so for invalid amounts fee was never created
if amount > 0:
    #sending to another network incurs a flat fee of 1 cedi
    if network == "yes" or network == "Yes":
        fee = fee + 1
    #this is how much the sender pays
    total = amount + fee
    print("Your fee is", fee, "and your total is:", total)

```
Prompt 2: are there any improvements, one at a time, maybe colour or layout etc?
Prompt 3: okay improve the first two

