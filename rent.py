## Input we need from the user
#Total rent
#Total food ordered for snacking
#Electricity units spend
#Charge per unit
#number of persons living in the flat

##Output
# Total amount you have to pay

rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of food you have ordered = "))
units = int(input("Enter the total electricity spent = "))
charge_perunit = int(input("Enter the the charge per unit = "))
persons = int(input("Number of persons living in a flat = "))

total_elec = units * charge_perunit

output = rent + food + total_elec // persons

print("Each person will pay : ", output)

