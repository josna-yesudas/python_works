# H=holiday
# p=present
# l=leave

attendance = ["H","P","P","P","P","L","H","H","P","P","P","P","L","H"]

# company_total number of working days

#total_number of leaves

#how many leaves taken consecutively

working_days=0

for a in attendance:

    if a !="H":

        working_days+=1

print(working_days)


leave_cnt=0

for a in attendance:

    if a=="L":

        leave_cnt+=1

print(leave_cnt)