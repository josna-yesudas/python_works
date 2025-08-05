#set number

number=1875

#set sum
sum=0

while(number!=0 ):#1875 !=0 

    last_digit=number %10 #1875 %10=5

    sum+=last_digit #0+5

    number=number // 10 

print(sum)
