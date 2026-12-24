montsip = int(input("Enter the amount to be invested monthly: "))
annrate = float(input("Enter the annual interest rate (in %): "))
years = int(input("Enter the number of years: "))

while montsip <=0 or years <=0 or annrate<=0:
    print("None of the following can be a zero !")
    montsip = int(input("Enter the amount to be invested monthly: "))
    annrate = float(input("Enter the annual interest rate (in %): "))
    years = int(input("Enter the number of years: "))

total = montsip * (( pow(1+annrate/12/100 , (years*12)) -1) / (annrate/12/100)) * (1 + annrate/12/100)
total_inv = montsip * years * 12
returns = total - total_inv

print("")
print(f"Total amount invested is ₹{total_inv:,.2f}")
print("")
print(f"The future value of your sip is ₹{total:,.2f}")
print("")
print(f"the total returns as per the given conditions is ₹{returns:,.2f} in a span of {years} years")
print("")