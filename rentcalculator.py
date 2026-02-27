# to make a rent calculator we need some information
# total rent
# total money spent on food
# total electricity unit used
# electricity unit rate in area
# no of person in room or appartment

#output
#total amount you have to pay

rent = int(input("Enter the Total rent of appartment :"))
food = int(input("Enter the total amount of money spent on food :"))
person_living = int(input("Enter the total amount of person living :"))
electricity_units = int(input("Enter the total amount of unit used :"))
electricity_per_unit = int(input("Enetr the cost of unit :"))

total_bill = electricity_units * electricity_per_unit

output = (food + rent + total_bill)// person_living
print("Total amount you have to pay = ",output)