purchase_price=int(input("enter purchase price:"))

profit_margin=int(input("enter profit margin in %:"))

profit=(profit_margin/100)*purchase_price

GST=8

selling_price=purchase_price + profit

gst_amount=(GST/100)*selling_price

total_cost=selling_price + gst_amount

print(total_cost)



