# number=153

# 3**3 + 5**3 + 1*3 = 153 (Armstrong Number)

#set number
#find digit count
#set sum as 0

# loop
#exponent
# #add exponent with sum
# remove last didgit
# display sum

number=153

count=len(str(number))

sum=0

while(number!=0):

    digit=number %10

    exponent=digit**count

    sum+=exponent

    number=number//10

print(sum)


