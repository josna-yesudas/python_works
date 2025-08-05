bill_total=int(input("enter bill total:"))

dines=int(input("enter number of dines:"))

tip_amount=int(input("enter tip amount:"))

total_amount=bill_total + tip_amount

individual_split= total_amount/dines

print(individual_split)