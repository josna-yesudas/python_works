number=2002 #set number

count=0 # set count

while(number!=0): # check 123!=0
     
     last_digit=number%10 # 123%10=3

     count+=1 #increment count by 1

     number=number // 10 #remove last digit
     
print(count)