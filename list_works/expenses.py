expenses=[10000,12000,13000,14000]

expenses[1]=12500

print(expenses)

#list iteration

#indexing

for i in range(0,len(expenses)):

    print(expenses[i])

#iterate

# for e in expenses:

   # print(e)

total_exp=0

#method 1

#for i in range(0,len(expenses)):

    #total_exp+=expenses[i]

#print(total_exp)

#method 2

for e in expenses:
     
    total_exp+=e

print(total_exp)

costly_exp=max(expenses)

print(costly_exp)

avg_expense=total_exp/len(expenses)

print(avg_expense)