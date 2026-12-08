#the variable amount collects the transfer amount and converts it to a decimal number
#the variable netqork asks the user if they are sending to a different network
amount = float(input("Transfer amount: "))
network = input("Sending to another network? Yes/No: ")

# any amounts entered that are 0 or below are invalid
# amount over 1000 cedis incur a 1.5% fe. Up toa 1000 cedis incur a 1% fee
if amount <= 0:
    print("Invalid amount")
elif amount > 1000:
    fee = amount * 0.015
else:
    amount * 0.01

#the program only continues with valid amounts,
#so for invalid amounts fee was never created
if amount > 0:
    #sending to another network incurs a flat fee of 1%
    if network == "yes" or network == "Yes":
        fee = fee + 1
    #this is how much the sender pays
    total = amount + fee
    print("Your fee is", fee, "and your total is:", total)


