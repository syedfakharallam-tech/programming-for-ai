food_price=int(input("Enter food price: "))
tax=0.1*food_price
print(tax)
discount=0.05*food_price
print(discount)
service_charge=100

final_bill=(food_price+tax)-discount+service_charge

print("your final bill is : ",final_bill)
