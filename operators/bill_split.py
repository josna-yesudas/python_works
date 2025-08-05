bill_amount=int(input("enter bill amount:"))

dines_count=int(input("enter dines count:"))

GST=8

gst_amount=(GST/100)*bill_amount

tip_amount=(12/100)*bill_amount

total_amount=gst_amount+tip_amount+bill_amount

individual_split=total_amount/dines_count

print(total_amount)

print(individual_split)