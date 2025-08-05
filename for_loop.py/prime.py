number=int(input("enter number:"))

is_prime=True

for i in range(2,number):
    
    if number%i==0:
        
        is_prime=False

        break

result=("prime number" if is_prime==True else "not a prime number")

print(result)