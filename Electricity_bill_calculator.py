
units = int(input("Enter electricity units: "))
charges=0
if units <= 200:
    charges = units * 0.5

elif units <= 400:
    charges = units * 0.65 + 100

elif units <= 600:
    charges = units * 0.80 + 200

else:
   charges = units * 1.25 + 425

print(charges)
