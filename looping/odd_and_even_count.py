number=int(input("enter number:"))

odd=0

even=0

while(number!=0):

    if number%2==0:

        even+=1

    else:
        odd+=1

    number=number//10

print("odd=",odd)

print("even=",even)

    