loan_amount=int(input("enter loan amount:"))

loan_tenure_in_year=int(input("enter loan tenure in year: "))

loan_tenure_in_months=loan_tenure_in_year*12

interest=9

monthly_interest_rate=interest/12/100

EMI=(loan_amount*monthly_interest_rate*(1+monthly_interest_rate)**loan_tenure_in_months)/((1+monthly_interest_rate)**loan_tenure_in_months-1)

total_interest_payable=(EMI*loan_tenure_in_months)-loan_amount

total_payable_amount=loan_amount+total_interest_payable

print("EMI =",EMI)

print("total interest payable =",total_interest_payable)

print("total payable amount=",total_payable_amount)